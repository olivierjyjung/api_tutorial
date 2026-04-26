"""
간단한 API 서버 예제
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="간단 API 서버")

# 데이터 저장소 (메모리)
items = {}
next_id = 1


# 데이터 모델
class Item(BaseModel):
    name: str
    price: float
    description: Optional[str] = None


@app.get("/")
def read_root():
    """홈"""
    return {
        "message": "API 서버가 실행 중입니다!",
        "문서": "http://localhost:8000/docs"
    }


@app.get("/items")
def get_items():
    """모든 아이템 가져오기"""
    return list(items.values())


@app.get("/items/{item_id}")
def get_item(item_id: int):
    """특정 아이템 가져오기"""
    if item_id not in items:
        raise HTTPException(status_code=404, detail="아이템을 찾을 수 없습니다")
    return items[item_id]


@app.post("/items")
def create_item(item: Item):
    """새 아이템 만들기"""
    global next_id
    
    new_item = {
        "id": next_id,
        "name": item.name,
        "price": item.price,
        "description": item.description
    }
    
    items[next_id] = new_item
    next_id += 1
    
    return {"message": "생성 완료", "item": new_item}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    """아이템 수정하기"""
    if item_id not in items:
        raise HTTPException(status_code=404, detail="아이템을 찾을 수 없습니다")
    
    items[item_id].update({
        "name": item.name,
        "price": item.price,
        "description": item.description
    })
    
    return {"message": "수정 완료", "item": items[item_id]}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    """아이템 삭제하기"""
    if item_id not in items:
        raise HTTPException(status_code=404, detail="아이템을 찾을 수 없습니다")
    
    deleted = items.pop(item_id)
    return {"message": "삭제 완료", "item": deleted}


if __name__ == "__main__":
    import uvicorn
    print("=" * 50)
    print("🚀 서버 시작!")
    print("📍 주소: http://localhost:8000")
    print("📚 문서: http://localhost:8000/docs")
    print("=" * 50)
    uvicorn.run(app, host="0.0.0.0", port=8000)
