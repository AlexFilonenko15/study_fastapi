from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI()

@app.get('/')
async def home() -> dict[str, str]:
    return {'home': 'message'}


@app.get('/contacts')
async def contacts() -> int:
    return 34

posts = [
    {'id': 1, 'title': 'News1', 'body': 'Text1'},
    {'id': 2, 'title': 'News2', 'body': 'Text2'},
    {'id': 3, 'title': 'News3', 'body': 'Text3'}
]

@app.get('/items')
async def items() -> list:
    return posts


@app.get('/items/{id}')
async def item(id: int) -> dict:
    for post in posts:
        if post['id'] == id:
            return post
    raise HTTPException(status_code=404, detail='Post not found')


@app.get('/search')
async def search(post_id: Optional[int] = None) -> dict:
    if post_id:        
        for post in posts:
            if post['id'] == post_id:
                return post
        raise HTTPException(status_code=404, detail='Post not found')
    else:
        return {'detail': 'No post id provided'}