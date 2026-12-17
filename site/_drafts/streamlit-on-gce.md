---
section: DE
published: false
---

# GCP VM에 Streamlit 배포하기

## 1. VM 생성

- 머신 유형 : e2-standard-4 (vCPU 4개, 메모리 16GB)
- 방화벽 : 스트림릿 전용 포트 추가

## 2. SSH 생성

### 로컬에서 pub 생성하기

- ⭐ VM 안에서 SSH 생성하면 안됨 - GCP 자체에서 접속 키를 리젠(만료)시키기 때문에 반드시 로컬에서 고정된 SSH 키를 확보해야 함
- [참고한 레퍼런스](https://wooiljeong.github.io/server/gce-vscode/)

```powershell
# 백업
New-Item -ItemType Directory -Force "$env:USERPROFILE\.ssh\_backup" | Out-Null
if (Test-Path "$env:USERPROFILE\.ssh\id_ed25519")    { Move-Item "$env:USERPROFILE\.ssh\id_ed25519"    "$env:USERPROFILE\.ssh\_backup\id_ed25519.bak" -Force }
if (Test-Path "$env:USERPROFILE\.ssh\id_ed25519.pub"){ Move-Item "$env:USERPROFILE\.ssh\id_ed25519.pub" "$env:USERPROFILE\.ssh\_backup\id_ed25519.pub.bak" -Force }

# 새 키 생성 (엔터 연타로 기본 경로)
ssh-keygen -t ed25519 -C "user@example.com" -f "$env:USERPROFILE\.ssh\id_ed25519"

# 공개키 확인(클립보드 복사)
Get-Content "$env:USERPROFILE\.ssh\id_ed25519.pub"
Get-Content "$env:USERPROFILE\.ssh\id_ed25519.pub" | Set-Clipboard

# 개인키 파일 헤더/인코딩 검증(정상이면 첫 줄이 아래 문자열)
Get-Content "$env:USERPROFILE\.ssh\id_ed25519" -TotalCount 1
# 기대값: -----BEGIN OPENSSH PRIVATE KEY-----
```

### GitHub에서 Add deploy key

- 키 클립보드 복사 → GitHub repo → Settings → Deploy keys → Add deploy key
  - 체크박스 "Allow write access" 필요시 체크 (대개 불필요)

- 등록 후 **Deploy keys** 목록에서 키 이름과 읽기 권한을 확인한다.

### 인스턴스 VM SSH 설정

- VM → 편집(Edit) → 보안(Security) > SSH 키 - 앞에 “ubuntu:” 꼭 붙이기

   ```text
   ubuntu:<여기에 방금 복사한 공개키 한 줄>
   ```

- gcloud > metadata: gcloud으로 접속해서 vm에도 넣어줌 (필수인지는 모르겠음)

   ```bash
   gcloud compute instances add-metadata example-vm \
     --zone=asia-northeast3-a \
     --project=example-project \
     --metadata "ssh-keys=ubuntu:<여기에 방금 복사한 공개키 한 줄>"
   ```

- OS Login이 켜져 있으면 메타데이터 키가 무시되므로 끄기

   ```bash
   gcloud compute instances add-metadata example-vm \
     --zone=asia-northeast3-a \
     --project=example-project \
     --metadata enable-oslogin=FALSE
   ```

- 출력 결과

  `Updated [https://www.googleapis.com/compute/v1/projects/example-project/zones/asia-northeast3-a/instances/example-vm].`

## 3. 접속 확인

### PowerShell (관리자) > 수동 SSH 접근 확인

```powershell
ssh -o IdentitiesOnly=yes -i "$env:USERPROFILE\.ssh\id_ed25519" ubuntu@192.0.2.10 -vvv
```

### VS Code > 접근 확인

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

## 4. 배포

### OS 세팅

```bash
# 시스템 업데이트
sudo apt update && sudo apt -y upgrade

# 필수 패키지
sudo apt install -y git python3 python3-venv python3-pip nginx

# 스왑(선택: 메모리 여유 없을 때 4GB)
sudo fallocate -l 4G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile swap swap defaults 0 0' | sudo tee -a /etc/fstab

# 파일디스크립터/네트워크 튜닝(동접 안정성 ↑)
echo '* soft nofile 100000' | sudo tee -a /etc/security/limits.conf
echo '* hard nofile 100000' | sudo tee -a /etc/security/limits.conf
echo 'fs.file-max=200000'   | sudo tee -a /etc/sysctl.conf
echo 'net.ipv4.tcp_tw_reuse=1' | sudo tee -a /etc/sysctl.conf
sudo sysctl -p
```

### 앱 환경 구성 & 깃 클론

```bash
# 작업 디렉토리
mkdir -p ~/app && cd ~/app

# 깃 클론(HTTPS 예시, 공개 리포지토리면 그대로)
git clone <https://github.com/example/streamlit-app.git> .
# 비공개면 토큰 or deploy key 사용
```

### 가상환경 생성 & 의존성 설치

```bash
# 파이썬 가상환경
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip

# 의존성 설치 (requirements.txt가 있으면)
pip install -r requirements.txt || pip install streamlit
```

### Streamlit 테스트

- 수동 테스트

   ```bash
   streamlit run app.py --server.address=0.0.0.0 --server.port=8501
   ```

- 웹 접속 테스트 → ⭐ 근데 `secrets.toml`이 없기 때문에 안될 것이므로 toml 만들기
  - 접속 주소 `http://<VM_IP>:8501`

   ```bash
   # 디렉터리/파일 생성
   mkdir -p /home/ubuntu/app/.streamlit

   # secrets.toml 생성
   nano /home/ubuntu/app/.streamlit/secrets.toml

   ~ toml 템플릿 채우기 ~ 

   # 저장 후 권한 최소화
   chmod 600 /home/ubuntu/app/.streamlit/secrets.toml
   ```

### systemd 서비스 등록 및 방화벽 설정

- systemd 서비스 등록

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

- 방화벽 (포트 8501)

   ```bash
   sudo ufw allow 8501
   sudo ufw enable
   ```

## 5. 재배포

### git push

```bash
git push origin main
```

### git pull

- 최신 커밋이 떠 있는지 확인

   ```bash
   # 0) 디렉토리 접근
   cd /home/ubuntu/app

   # 최신 커밋이 떠 있는지 확인
   git fetch origin
   echo "LOCAL : $(git rev-parse --short HEAD)"
   echo "REMOTE: $(git rev-parse --short origin/main)"
   ```

- 원격 갱신/리베이스

   ```bash
   # 0) 워킹트리 확인
   git status

   # 1) 원격 갱신/리베이스
   git pull --rebase origin main

   # 2) venv 활성화 + 의존성(바뀐 것만 설치됨)
   source .venv/bin/activate
   PIP_ONLY_BINARY=":all:" pip install --no-cache-dir -r requirements.txt -i <https://pypi.org/simple>

   # 3) (유닛 파일 바꿨을 때만) 데몬 리로드
   # sudo systemctl daemon-reload

   # 4) 재시작
   sudo systemctl restart streamlit

   # 5) 헬스체크
   sudo systemctl status streamlit --no-pager
   curl -s -I <http://127.0.0.1:8501> | head -n1
   journalctl -u streamlit -n 50 --no-pager

   #6) 정말 최신 커밋이 떠 있는지 확인 (해시 동일)
   cd /home/ubuntu/app
   git fetch origin
   echo "LOCAL : $(git rev-parse --short HEAD)"
   echo "REMOTE: $(git rev-parse --short origin/main)"
   ```

```text
LOCAL : abc1234
REMOTE: abc1234
```
