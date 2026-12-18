---
title: "GCP VM에 Streamlit 배포하기"
section: DE
tags: ["bash", "gcp", "streamlit", "systemd"]
description: "GCP VM에 로컬 SSH 키로 접속 환경을 만들고 Streamlit 앱을 systemd 서비스로 배포하는 절차."
published: false
---

## 요약

GCP Compute Engine VM에 Streamlit 앱을 systemd 서비스로 배포한다. 로컬에서 만든 SSH 키로 접속 환경을 만들고, 재배포는 git pull과 서비스 재시작으로 처리한다.

## 서론

로컬 명령은 Windows PowerShell 기준이다. VM 생성부터 배포, 재배포까지 실행 순서대로 적었다.

## 본론

### 1. VM 생성

- 머신 유형: e2-standard-4 (vCPU 4개, 메모리 16GB)
- 방화벽: Streamlit 전용 포트 추가

### 2. SSH 생성

먼저 로컬에서 공개키를 생성한다.

> **주의** SSH 키는 로컬에서 생성한다. VM 안에서 생성한 키는 GCP가 만료시키므로 로컬에서 고정된 키를 확보해야 한다.
{: .prompt-warning }

[GCE에 VS Code로 접속하는 안내](https://wooiljeong.github.io/server/gce-vscode/)를 참고했다.

```powershell
# 기존 키 백업
New-Item -ItemType Directory -Force "$env:USERPROFILE\.ssh\_backup" | Out-Null
if (Test-Path "$env:USERPROFILE\.ssh\id_ed25519")    { Move-Item "$env:USERPROFILE\.ssh\id_ed25519"    "$env:USERPROFILE\.ssh\_backup\id_ed25519.bak" -Force }
if (Test-Path "$env:USERPROFILE\.ssh\id_ed25519.pub"){ Move-Item "$env:USERPROFILE\.ssh\id_ed25519.pub" "$env:USERPROFILE\.ssh\_backup\id_ed25519.pub.bak" -Force }

# 새 키 생성. Enter를 눌러 기본 경로를 사용한다
ssh-keygen -t ed25519 -C "user@example.com" -f "$env:USERPROFILE\.ssh\id_ed25519"

# 공개키 확인과 클립보드 복사
Get-Content "$env:USERPROFILE\.ssh\id_ed25519.pub"
Get-Content "$env:USERPROFILE\.ssh\id_ed25519.pub" | Set-Clipboard

# 개인키 첫 줄 확인. 정상이면 -----BEGIN OPENSSH PRIVATE KEY----- 가 나온다
Get-Content "$env:USERPROFILE\.ssh\id_ed25519" -TotalCount 1
```

GitHub 저장소에 Deploy key를 등록한다.

- 복사한 공개키를 GitHub 저장소의 Settings > Deploy keys > Add deploy key에 등록한다.
- 쓰기가 필요할 때만 Allow write access를 체크한다. 대개 필요 없다.
- 등록 후 Deploy keys 목록에서 키 이름과 읽기 권한을 확인한다.

VM 인스턴스에 공개키를 등록한다.

- 편집 화면의 보안 항목에 있는 SSH 키에 등록한다. 키 앞에 `ubuntu:`를 붙인다.

   ```text
   ubuntu:<여기에 방금 복사한 공개키 한 줄>
   ```

- gcloud로 인스턴스 메타데이터에도 같은 키를 넣었다. 이 단계가 필수인지는 확인하지 못했다.

   ```bash
   gcloud compute instances add-metadata example-vm \
     --zone=asia-northeast3-a \
     --project=example-project \
     --metadata "ssh-keys=ubuntu:<여기에 방금 복사한 공개키 한 줄>"
   ```

- OS Login이 켜져 있으면 메타데이터 키가 무시되므로 끈다.

   ```bash
   gcloud compute instances add-metadata example-vm \
     --zone=asia-northeast3-a \
     --project=example-project \
     --metadata enable-oslogin=FALSE
   ```

- 성공하면 다음을 출력한다.

   ```text
   Updated [https://www.googleapis.com/compute/v1/projects/example-project/zones/asia-northeast3-a/instances/example-vm].
   ```

### 3. 접속 확인

관리자 권한 PowerShell에서 수동 접속을 확인한다.

```powershell
ssh -o IdentitiesOnly=yes -i "$env:USERPROFILE\.ssh\id_ed25519" ubuntu@192.0.2.10 -vvv
```

VS Code 원격 접속을 설정한다.

```powershell
ssh -i C:\Users\user\.ssh\id_ed25519 ubuntu@192.0.2.10
```

```sshconfig
Host 192.0.2.10
    HostName 192.0.2.10
    User ubuntu
    IdentityFile C:/Users/user/.ssh/id_ed25519
    IdentitiesOnly yes
    ServerAliveInterval 30
    ServerAliveCountMax 4
```

### 4. 배포

OS를 세팅한다.

```bash
# 시스템 업데이트
sudo apt update && sudo apt -y upgrade

# 필수 패키지
sudo apt install -y git python3 python3-venv python3-pip nginx

# 스왑 생성. 메모리 여유가 없을 때만 4GB로 잡는다
sudo fallocate -l 4G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile swap swap defaults 0 0' | sudo tee -a /etc/fstab

# 파일 디스크립터와 네트워크 튜닝. 동시 접속 안정성을 높인다
echo '* soft nofile 100000' | sudo tee -a /etc/security/limits.conf
echo '* hard nofile 100000' | sudo tee -a /etc/security/limits.conf
echo 'fs.file-max=200000'   | sudo tee -a /etc/sysctl.conf
echo 'net.ipv4.tcp_tw_reuse=1' | sudo tee -a /etc/sysctl.conf
sudo sysctl -p
```

앱 디렉토리를 만들고 저장소를 클론한다.

```bash
# 작업 디렉토리
mkdir -p ~/app && cd ~/app

# 깃 클론. 공개 저장소는 HTTPS 주소를 그대로 쓴다
git clone https://github.com/example/streamlit-app.git .
# 비공개 저장소는 토큰이나 deploy key를 사용한다
```

가상환경을 만들고 의존성을 설치한다.

```bash
# 파이썬 가상환경
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip

# 의존성 설치. requirements.txt가 있으면 그대로 사용한다
pip install -r requirements.txt || pip install streamlit
```

Streamlit을 수동으로 실행해 확인한다.

```bash
streamlit run app.py --server.address=0.0.0.0 --server.port=8501
```

접속 주소는 `http://<VM_IP>:8501`이다.

> **주의** `secrets.toml`이 없으면 앱이 실행되지 않는다. 웹 접속 테스트 전에 만든다.
{: .prompt-warning }

```bash
# 디렉터리 생성
mkdir -p /home/ubuntu/app/.streamlit

# secrets.toml 생성. 편집기에서 템플릿 값을 채우고 저장한다
nano /home/ubuntu/app/.streamlit/secrets.toml

# 저장 후 권한 최소화
chmod 600 /home/ubuntu/app/.streamlit/secrets.toml
```

systemd 서비스로 등록하고 방화벽을 연다.

```bash
sudo nano /etc/systemd/system/streamlit.service
```

```ini
[Unit]
Description=Streamlit app
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/app
ExecStart=/home/ubuntu/app/.venv/bin/streamlit run app.py --server.address=0.0.0.0 --server.port=8501
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable streamlit
sudo systemctl start streamlit
sudo systemctl status streamlit --no-pager
```

방화벽에서 포트 8501을 연다.

```bash
sudo ufw allow 8501
sudo ufw enable
```

### 5. 재배포

로컬에서 변경을 푸시한다.

```bash
git push origin main
```

VM에서 최신 커밋을 받아 재시작한다.

```bash
# 0) 디렉토리 접근과 워킹트리 확인
cd /home/ubuntu/app
git status

# 1) 원격 갱신과 리베이스
git fetch origin
git pull --rebase origin main

# 2) venv 활성화와 의존성 설치. 바뀐 것만 설치된다
source .venv/bin/activate
PIP_ONLY_BINARY=":all:" pip install --no-cache-dir -r requirements.txt -i https://pypi.org/simple

# 3) 유닛 파일을 바꿨을 때만 데몬 리로드
# sudo systemctl daemon-reload

# 4) 재시작
sudo systemctl restart streamlit

# 5) 헬스체크
sudo systemctl status streamlit --no-pager
curl -s -I http://127.0.0.1:8501 | head -n1
journalctl -u streamlit -n 50 --no-pager

# 6) 로컬과 원격의 커밋 해시가 같은지 확인
git fetch origin
echo "LOCAL : $(git rev-parse --short HEAD)"
echo "REMOTE: $(git rev-parse --short origin/main)"
```

```text
LOCAL : abc1234
REMOTE: abc1234
```

## 결론

서비스 상태가 `active (running)`이고 로컬과 원격의 커밋 해시가 같으면 배포가 끝난 것이다. 이후 변경은 재배포 절차를 반복해 반영한다.
