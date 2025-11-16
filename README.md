# LLM Models Update System

> 사용자 요청 시 최신 LLM 모델 정보를 제공하는 자동화 시스템

## 🎯 개요

이 시스템은 주요 LLM 벤더들의 최신 모델 정보를 중앙에서 관리하고, API를 통해 사용자에게 실시간으로 제공합니다.

## 📁 파일 구조

```
llmmodels-update-system/
├── llm_models_config.json          # 중앙 모델 설정 데이터베이스
├── llm_model_updater.py             # 모델 정보 업데이트 도구
├── api_server.py                    # REST API 서버
├── client_fetch.py                  # 클라이언트 스크립트
├── requirements.txt                 # Python 의존성
├── LLM_API_MODELS_README.md         # 자동 생성된 모델 가이드
├── API_USAGE_GUIDE.md               # API 사용 가이드
└── README.md                        # 이 파일
```

## 🚀 빠른 시작

### 1. 의존성 설치
```bash
pip install -r requirements.txt
```

### 2. API 서버 실행
```bash
python api_server.py
```
서버가 http://localhost:5000 에서 실행됩니다.

### 3. 클라이언트로 JSON 가져오기
```bash
# JSON 파일 다운로드
python client_fetch.py download

# 전체 설정 조회
python client_fetch.py config

# 특정 벤더 조회
python client_fetch.py vendor openai
```

## 📡 주요 API 엔드포인트

| 엔드포인트 | 설명 |
|-----------|------|
| `GET /api/config` | 전체 모델 설정 JSON 반환 |
| `GET /api/config/download` | JSON 파일 다운로드 |
| `GET /api/models/current` | 현재 활성 모델 목록 |
| `GET /api/models/legacy` | Legacy 모델 목록 |
| `GET /api/models/vendor/<vendor>` | 특정 벤더 모델 조회 |
| `GET /api/search?q=<query>` | 모델 검색 |
| `GET /api/metadata` | 메타데이터 조회 |
| `GET /health` | 서버 상태 확인 |

## 🔧 관리 도구

### 모델 업데이트
```bash
# 대화형 업데이트 모드
python llm_model_updater.py update

# README 재생성
python llm_model_updater.py generate

# 버전 업데이트
python llm_model_updater.py version
```

## 💡 사용 예시

### Python에서 사용
```python
import requests

# 전체 설정 가져오기
response = requests.get('http://localhost:5000/api/config')
config = response.json()

# OpenAI 모델 조회
response = requests.get('http://localhost:5000/api/models/vendor/openai')
openai_models = response.json()
```

### 웹 브라우저에서 사용
```
http://localhost:5000/api/config/download
```
브라우저에서 접속하면 JSON 파일이 자동으로 다운로드됩니다.

### 명령줄에서 사용
```bash
# cURL로 다운로드
curl -O http://localhost:5000/api/config/download

# jq로 파싱
curl http://localhost:5000/api/config | jq '.models.current'
```

## 📊 지원 벤더

- **OpenAI** (GPT-5, GPT-4.1, o3-pro 등)
- **Google** (Gemini 2.5 Pro/Flash 등)
- **Anthropic** (Claude Opus 4.1, Sonnet 4 등)
- **Meta** (LLaMA 4 등)
- **xAI** (Grok-4)
- **DeepSeek** (V3.1, R1)
- **Alibaba** (Qwen3)
- **오픈소스** (EXAONE 등)

## 📖 상세 문서

- [API 사용 가이드](API_USAGE_GUIDE.md) - API 서버 및 클라이언트 상세 사용법
- [모델 레퍼런스](LLM_API_MODELS_README.md) - 최신 LLM 모델명 및 API 정보

## 🔄 업데이트 주기

- **메타데이터**: 자동 버전 관리
- **모델 정보**: 수동 업데이트 (대화형 도구 사용)
- **README**: 자동 생성
- **업데이트 주기**: 3개월 (설정 가능)

## 🌐 원격 배포

### Gunicorn으로 프로덕션 서버 실행
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api_server:app
```

### Docker 배포 (선택사항)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "api_server:app"]
```

```bash
docker build -t llm-models-api .
docker run -p 5000:5000 llm-models-api
```

## 🛠️ 트러블슈팅

### 포트 충돌
`api_server.py`의 포트 번호를 변경하세요:
```python
app.run(host='0.0.0.0', port=8080, debug=True)
```

### 패키지 누락
```bash
pip install flask flask-cors requests
```

### 서버 연결 실패
```bash
python client_fetch.py health
```

## 📝 TODO

- [ ] 자동 크롤링 기능 추가
- [ ] 웹 UI 대시보드 개발
- [ ] Docker Compose 설정
- [ ] 모델 성능 벤치마크 추가
- [ ] 알림 시스템 (이메일/슬랙)

## 📄 라이선스

MIT License

## 🤝 기여

이슈 및 PR 환영합니다!

---

**마지막 업데이트**: 2025-11-16
