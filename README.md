# API 사용법 가이드

## API가 뭔가요?

**API**는 프로그램들이 서로 소통하는 방법입니다.
- 클라이언트가 "이 데이터 주세요" 요청 → 서버가 데이터 응답

## 가장 많이 쓰는 4가지 작업

| 작업 | HTTP 메서드 | 예시 |
|------|------------|------|
| 데이터 가져오기 | GET | 게시글 목록 보기 |
| 데이터 만들기 | POST | 새 게시글 작성 |
| 데이터 수정하기 | PUT | 게시글 수정 |
| 데이터 삭제하기 | DELETE | 게시글 삭제 |

## 빠른 시작

### 1. 설치
```bash
pip install fastapi uvicorn requests
```

### 2. 서버 실행
```bash
python server.py
```
→ http://localhost:8000 에서 실행됨

### 3. API 문서 보기
브라우저에서 http://localhost:8000/docs 열기
→ 모든 API를 바로 테스트할 수 있음!

### 4. Python으로 사용하기
```bash
python client.py
```

## cURL로 테스트하기

```bash
# 목록 보기
curl http://localhost:8000/items

# 추가하기
curl -X POST http://localhost:8000/items \
  -H "Content-Type: application/json" \
  -d '{"name": "노트북", "price": 1500000}'

# 조회하기
curl http://localhost:8000/items/1

# 삭제하기
curl -X DELETE http://localhost:8000/items/1
```

## HTTP 상태 코드 (에러 코드)

API 요청 후 서버가 보내는 응답 코드입니다.

### ✅ 성공 (2xx)
- **200** - 성공 (요청이 잘 처리됨)
- **201** - 생성 완료 (새로운 데이터가 만들어짐)

### ❌ 클라이언트 에러 (4xx) - 요청이 잘못됨
- **400** - 잘못된 요청 (필수 값이 없거나 형식이 틀림)
- **401** - 인증 필요 (로그인 해야 함)
- **403** - 권한 없음 (접근 불가)
- **404** - 없음 (찾는 데이터가 없음)
- **422** - 검증 실패 (데이터 형식이 맞지 않음)

### 💥 서버 에러 (5xx) - 서버에 문제가 생김
- **500** - 서버 오류 (서버 내부 버그)
- **502** - 게이트웨이 오류 (서버 연결 실패)
- **503** - 서비스 불가 (서버가 너무 바쁘거나 점검 중)

### 예제

```python
import requests

response = requests.get("http://localhost:8000/items/1")

if response.status_code == 200:
    print("성공!", response.json())
elif response.status_code == 404:
    print("아이템을 찾을 수 없습니다")
elif response.status_code >= 500:
    print("서버 오류")
```

---

## 그게 전부입니다!

- `server.py` - API 서버 코드
- `client.py` - Python으로 API 사용하는 예제
- http://localhost:8000/docs - 자동 생성된 API 문서

**더 배우고 싶다면:**
- FastAPI 공식 문서: https://fastapi.tiangolo.com/
