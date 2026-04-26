"""
커스텀 API 엔드포인트 호출 예제
원하는 URL로 API 요청을 보낼 수 있습니다.
"""
import requests
import base64


OPENAI_URL = "https://aac-api.navercorp.com/v1/chat/completions"
OPENAI_API_KEY = ""

NAMC_URL = "https://namc-aigw.io.naver.com/chat/completions"
NAMC_API_KEY = ""

def call_api(url=OPENAI_URL, data=None, headers=None, method="POST"):
    """
    커스텀 엔드포인트로 API 호출
    
    Args:
        url: API 엔드포인트 URL
        data: 보낼 데이터 (딕셔너리)
        headers: HTTP 헤더 (딕셔너리)
        method: HTTP 메서드 (GET, POST, PUT, DELETE)
    """
    print("=" * 50)
    print(f"🚀 API 호출: {method} {url}")
    print("=" * 50)
    
    
    # 요청 보내기
    # vllm 은 post 만
    response = requests.post(url, headers=headers, json=data)
    
    # 응답 확인
    print(f"\n📡 상태 코드: {response.status_code}")
    
    if response.status_code == 200:
        print(f"✅ 성공!")
        try:
            result = response.json()
            print(f"\n응답 데이터:")
            print(result)
            return result
        except:
            print(response.text)
            return response.text
    else:
        print(f"❌ 오류 발생")
        print(response.text)
        return None


# ========================================
# 실행 예제
# ========================================
def main():
    
    # 필요한 경우 헤더 추가 (API 키, 인증 토큰 등)
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {NAMC_API_KEY}",  # 필요시 추가
    }
    
    # openai vllm 에 맞는 json data 

    image_b64 = base64.b64encode(open("/root/tutorial_2/ctd.png", "rb").read()).decode("utf-8")

    data = {
        "messages": 
            [
                {
                    "role": "user",
                    "content": 
                        [ 
                            { "type": "text", 
                            "text": "이 이미지는 무엇을 의미하는지 설명해줘" 
                            },
                            { "type": "image_url", 
                            "image_url": { "url": f"data:image/png;base64,{image_b64}" } 
                            }
                        ]

                },
            ],
        "model": "gemma-3-12b-it"
    }
    
    try:
        # API 호출
        result = call_api(
            url=NAMC_URL,
            headers=headers,
            data=data,
            method="POST",
        )
        
        print("\n" + "=" * 50)
        print("✅ 완료!")
        print("=" * 50)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ 서버에 연결할 수 없습니다!")
        print("URL을 확인하세요")
    except Exception as e:
        print(f"\n❌ 오류 발생: {e}")


if __name__ == "__main__":
    main()
