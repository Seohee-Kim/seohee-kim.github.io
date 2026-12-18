---
title: "systemd로 Python 앱 상시 실행하기"
section: DE
tags: ["bash", "systemd"]
description: "서버 부팅 시 Python 앱을 자동 시작하고 종료 시 재시작하는 systemd 서비스 등록 절차."
published: false
---

## 요약

오렌지 대시보드와 네이버 스마트플레이스 수집기, 두 Python 앱을 systemd 서비스로 등록하는 절차다. 등록하면 서버가 부팅될 때 앱이 자동으로 시작하고, 앱 프로세스가 종료되면 5초 후 다시 시작한다.

## 서론

`systemctl stop`으로 직접 중지한 서비스는 자동으로 재시작하지 않는다. 아래 절차는 오렌지 대시보드를 예로 적었다. 수집기는 서비스별 설정값의 값으로 바꿔 같은 절차를 적용한다.

## 본론

### 서비스별 설정값

| 항목 | 오렌지 대시보드 | 네이버 스마트플레이스 수집기 |
| --- | --- | --- |
| 서비스명 | `orange` | `naver-smartplace` |
| 서비스 파일 | `/etc/systemd/system/orange.service` | `/etc/systemd/system/naver-smartplace.service` |
| 포트 예시 | `8000` | `8010` |

- `User`에는 앱을 실행할 Linux 계정을 적는다.
- `WorkingDirectory`에는 프로젝트 폴더의 절대 경로를 적는다.
- `ExecStart`에는 가상환경의 Python 실행 파일과 앱 진입 파일을 적는다.
- `Description`에는 서비스 이름이나 용도를 적는다.
- `RestartSec`에는 재시작 전 대기 시간을 초 단위로 적는다.
- 아래 `PORT`는 기존 프로세스를 찾을 때 사용한다. 앱의 실제 포트는 앱 코드나 환경 설정에서 확인한다.

### 1. 기존 앱 중지

등록 전에 해당 포트를 사용 중인 프로세스를 확인한다.

```bash
PORT=8000
sudo lsof -nP -iTCP:"$PORT" -sTCP:LISTEN
```

- 출력이 없으면 서비스 파일을 만든다.
- 터미널에서 직접 실행한 앱은 해당 터미널에서 <kbd>Ctrl</kbd> + <kbd>C</kbd>로 종료한다.
- 백그라운드에서 실행했다면 `COMMAND`, `USER`, `PID`를 확인한다. 아래 예시의 `12345`를 해당 앱의 PID로 바꾼다.

```bash
kill -TERM 12345
```

### 2. 서비스 파일 생성

등록에는 `sudo` 권한이 필요하다. 아래 명령은 같은 경로에 파일이 있으면 내용을 덮어쓴다.

```bash
sudo tee /etc/systemd/system/orange.service > /dev/null <<'EOF'
[Unit]
Description=Orange dashboard
After=network-online.target
Wants=network-online.target

[Service]
User=appuser
WorkingDirectory=/home/appuser/orange-2
ExecStart=/home/appuser/orange-2/.venv/bin/python app.py
Restart=always
RestartSec=5
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
EOF
```

### 3. 자동 시작 등록과 실행 확인

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now orange
systemctl is-enabled orange
systemctl status orange --no-pager
```

- `enabled`이면 서버 부팅 시 자동으로 시작한다.
- `active (running)`이면 서비스가 실행 중이다.

### 4. 등록 후 관리 명령

같은 터미널에서 관리할 서비스명을 먼저 지정한다. 수집기를 관리할 때는 첫 줄을 `SERVICE=naver-smartplace`로 바꾼다.

```bash
SERVICE=orange

# 서비스 상태 확인
systemctl status "$SERVICE" --no-pager

# 실시간 로그 확인 (Ctrl+C로 로그 보기 종료)
journalctl -u "$SERVICE" -f

# 최근 로그 100줄 확인
journalctl -u "$SERVICE" -n 100 --no-pager
```

앱 코드를 바꾼 뒤에는 서비스를 재시작한다.

```bash
sudo systemctl restart "$SERVICE"
```

서비스 파일을 바꾼 뒤에는 설정을 다시 읽고 재시작한다.

```bash
sudo systemctl daemon-reload
sudo systemctl restart "$SERVICE"
```

서비스를 중지한다.

```bash
sudo systemctl stop "$SERVICE"
```

중지한 서비스를 다시 시작한다.

```bash
sudo systemctl start "$SERVICE"
```

## 결론

두 서비스 모두 같은 절차로 등록한다. 서비스 파일의 값만 서비스별 설정값 표에 따라 바꾼다. 등록 뒤 상태 확인, 재시작, 중지는 등록 후 관리 명령의 명령으로 처리한다.
