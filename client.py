"""
API 사용 예제 - Python requests 라이브러리 사용
"""
import requests

BASE_URL = "http://localhost:8000"


def main():
    print("=" * 50)
    print("🚀 API 사용 예제")
    print("=" * 50)
    
    # 1. 아이템 만들기
    print("\n[1] 아이템 생성")
    response = requests.post(
        f"{BASE_URL}/items",
        json={"name": "노트북", "price": 1500000, "description": "고성능 노트북"}
    )
    print(f"✅ {response.json()}")
    
    # 2. 아이템 목록 보기
    print("\n[2] 아이템 목록")
    response = requests.get(f"{BASE_URL}/items")
    items = response.json()
    for item in items:
        print(f"   - {item['name']}: {item['price']:,}원")
    
    # 3. 특정 아이템 보기
    print("\n[3] 아이템 조회 (ID=1)")
    response = requests.get(f"{BASE_URL}/items/1")
    print(f"✅ {response.json()}")
    
    # 4. 아이템 수정
    print("\n[4] 아이템 수정")
    response = requests.put(
        f"{BASE_URL}/items/1",
        json={"name": "노트북", "price": 1300000, "description": "할인!"}
    )
    print(f"✅ {response.json()}")
    
    # 5. 아이템 삭제
    print("\n[5] 아이템 삭제")
    response = requests.delete(f"{BASE_URL}/items/1")
    print(f"✅ {response.json()}")
    
    print("\n" + "=" * 50)
    print("✅ 완료!")
    print("=" * 50)


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n❌ 서버에 연결할 수 없습니다!")
        print("먼저 서버를 실행하세요: python server.py")
