# LLM Models Config API 사용 가이드

## 📦 설치

### 1. 필요 패키지 설치
```bash
pip install -r requirements.txt
```

또는 개별 설치:
```bash
pip install flask flask-cors requests
```

---

## 🚀 서버 실행

### 서버 시작
```bash
python api_server.py
```

서버가 실행되면:
- **URL**: http://localhost:5000
- **포트**: 5000 (기본값)
- **자동 새로고침**: 활성화됨 (debug mode)

---

## 📡 API 엔드포인트

### 1. 전체 설정 조회
```bash
GET http://localhost:5000/api/config
```

**응답 예시:**
```json
{
  "metadata": {...},
  "models": {
    "current": {...},
    "legacy": {...}
  },
  "deprecation_schedule": {...}
}
```

### 2. JSON 파일 다운로드
```bash
GET http://localhost:5000/api/config/download
```
- 날짜가 포함된 파일명으로 자동 다운로드
- 파일명 예: `llm_models_config_20251116.json`

### 3. 현재 모델 목록만 조회
```bash
GET http://localhost:5000/api/models/current
```

### 4. Legacy 모델 목록만 조회
```bash
GET http://localhost:5000/api/models/legacy
```

### 5. 특정 벤더의 모델 조회
```bash
GET http://localhost:5000/api/models/vendor/openai
GET http://localhost:5000/api/models/vendor/google
GET http://localhost:5000/api/models/vendor/anthropic
```

**응답 예시:**
```json
{
  "vendor": "openai",
  "current": {
    "vendor": "OpenAI",
    "models": [...]
  },
  "legacy": ["GPT-3.5", "GPT-4", ...]
}
```

### 6. 모델 검색
```bash
GET http://localhost:5000/api/search?q=gpt
GET http://localhost:5000/api/search?q=reasoning
```

**응답 예시:**
```json
{
  "query": "gpt",
  "count": 3,
  "results": [
    {
      "vendor": "OpenAI",
      "name": "GPT-5",
      "api_name": "gpt-5",
      ...
    }
  ]
}
```

### 7. 메타데이터 조회
```bash
GET http://localhost:5000/api/metadata
```

### 8. 지원 종료 일정 조회
```bash
GET http://localhost:5000/api/deprecation
```

### 9. 서버 상태 확인
```bash
GET http://localhost:5000/health
```

---

## 🖥️ 클라이언트 스크립트 사용법

### 기본 사용법
```bash
# 서버가 실행 중이어야 합니다!
python client_fetch.py <명령어> [옵션]
```

### 명령어 목록

#### 1. JSON 파일 다운로드
```bash
# 자동 파일명으로 다운로드
python client_fetch.py download

# 특정 파일명으로 다운로드
python client_fetch.py download my_config.json
```

#### 2. 전체 설정 조회
```bash
# 화면에 출력
python client_fetch.py config

# 파일로 저장
python client_fetch.py config saved_config.json
```

#### 3. 현재 모델 목록 조회
```bash
python client_fetch.py current
```

#### 4. 특정 벤더 모델 조회
```bash
python client_fetch.py vendor openai
python client_fetch.py vendor google
python client_fetch.py vendor anthropic
```

#### 5. 모델 검색
```bash
python client_fetch.py search gpt
python client_fetch.py search reasoning
python client_fetch.py search 추론
```

#### 6. 메타데이터 조회
```bash
python client_fetch.py metadata
```

#### 7. 서버 상태 확인
```bash
python client_fetch.py health
```

---

## 🌐 웹 브라우저에서 사용

### 브라우저로 직접 접근
```
http://localhost:5000/                          # API 문서
http://localhost:5000/api/config                # JSON 조회
http://localhost:5000/api/config/download       # 파일 다운로드
http://localhost:5000/api/models/current        # 현재 모델
http://localhost:5000/api/models/vendor/openai  # OpenAI 모델
http://localhost:5000/api/search?q=gpt          # 검색
http://localhost:5000/health                    # 상태 확인
```

---

## 📝 프로그래밍 언어별 사용 예시

### Python
```python
import requests

# 전체 설정 가져오기
response = requests.get('http://localhost:5000/api/config')
config = response.json()

# 특정 벤더 모델 검색
response = requests.get('http://localhost:5000/api/models/vendor/openai')
openai_models = response.json()

# 모델 검색
response = requests.get('http://localhost:5000/api/search', params={'q': 'gpt'})
search_results = response.json()
```

### JavaScript (Node.js)
```javascript
const axios = require('axios');

// 전체 설정 가져오기
axios.get('http://localhost:5000/api/config')
  .then(response => {
    console.log(response.data);
  });

// 모델 검색
axios.get('http://localhost:5000/api/search', {
  params: { q: 'reasoning' }
})
  .then(response => {
    console.log(response.data);
  });
```

### JavaScript (브라우저)
```javascript
// Fetch API 사용
fetch('http://localhost:5000/api/config')
  .then(response => response.json())
  .then(data => console.log(data));

// 모델 검색
fetch('http://localhost:5000/api/search?q=gpt')
  .then(response => response.json())
  .then(data => console.log(data));
```

### cURL
```bash
# 전체 설정 조회
curl http://localhost:5000/api/config

# JSON 파일 다운로드
curl -O http://localhost:5000/api/config/download

# 특정 벤더 조회
curl http://localhost:5000/api/models/vendor/anthropic

# 모델 검색
curl "http://localhost:5000/api/search?q=gpt"
```

---

## 🔧 고급 사용법

### 원격 서버 배포

#### 1. 공개 IP로 실행
`api_server.py` 수정:
```python
app.run(host='0.0.0.0', port=5000, debug=False)
```

#### 2. 프로덕션 서버 사용 (Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api_server:app
```

#### 3. HTTPS 설정
```bash
gunicorn -w 4 -b 0.0.0.0:443 \
  --certfile=cert.pem --keyfile=key.pem \
  api_server:app
```

### 클라이언트에서 원격 서버 사용
```python
from client_fetch import LLMConfigClient

# 원격 서버 연결
client = LLMConfigClient(base_url='http://your-server.com:5000')
config = client.fetch_full_config()
```

---

## 🔄 자동화 예시

### 1. 정기적으로 최신 설정 다운로드 (Cron)
```bash
# 매일 오전 9시에 실행
0 9 * * * cd /path/to/project && python client_fetch.py download
```

### 2. Python 스크립트에서 자동 업데이트
```python
import schedule
import time
from client_fetch import LLMConfigClient

def update_config():
    client = LLMConfigClient()
    client.download_config('latest_config.json')
    print("✅ 설정 업데이트 완료")

# 매 시간마다 실행
schedule.every().hour.do(update_config)

while True:
    schedule.run_pending()
    time.sleep(60)
```

---

## 🛠️ 트러블슈팅

### 포트 5000이 이미 사용 중
```python
# api_server.py 수정
app.run(host='0.0.0.0', port=8080, debug=True)
```

### CORS 오류
- 이미 CORS가 활성화되어 있습니다
- 특정 도메인만 허용하려면:
```python
CORS(app, resources={r"/api/*": {"origins": "http://your-domain.com"}})
```

### 연결 실패
```bash
# 서버 상태 확인
python client_fetch.py health

# 방화벽 확인 (Windows)
netsh advfirewall firewall add rule name="Flask API" dir=in action=allow protocol=TCP localport=5000
```

---

## 📊 실전 활용 예시

### 예시 1: CI/CD 파이프라인에서 사용
```yaml
# .github/workflows/update-models.yml
jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - name: Fetch latest config
        run: |
          pip install requests
          python client_fetch.py download models.json
      - name: Commit changes
        run: |
          git add models.json
          git commit -m "Update LLM models config"
          git push
```

### 예시 2: 알림 시스템
```python
from client_fetch import LLMConfigClient
import smtplib

client = LLMConfigClient()
metadata = client.get_metadata()

if metadata['version'] != '1.0':
    # 이메일 알림 전송
    print(f"새 버전 발견: {metadata['version']}")
```

---

## 📄 라이선스
MIT License

---

## 🤝 기여
이슈나 PR은 언제든 환영합니다!
