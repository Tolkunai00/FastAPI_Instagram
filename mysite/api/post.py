from mysite.database.models import Post
from mysite.database.schema import PostOutSchema, PostInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List

post_router = APIRouter(prefix='/post', tags=['Post CRUD'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@post_router.post('/', response_model=PostOutSchema)
async def create_post(post: PostInputSchema,
                          db: Session = Depends(get_db)):
    post_db = Post(**post.dict())
    db.add(post_db)
    db.commit()
    db.refresh(post_db)
    return post_db


@post_router.get('/', response_model=List[PostOutSchema])
async def list_post(db: Session = Depends(get_db)):
    return db.query(Post).all()


@post_router.get('/{post_id}', response_model=PostOutSchema)
async def detail_post(post_id: int,
                          db: Session = Depends(get_db)):
    post_db = db.query(Post).filter(Post.id==post_id).first()

    if not post_db:
        raise HTTPException(detail='Мындай пост жок', status_code=400)
    return post_db


@post_router.put('/{post_id}', response_model=dict)
async def update_post(post_id: int,
                          post: PostInputSchema,
                          db: Session = Depends(get_db)):
    post_db = db.query(Post).filter(Post.id == post_id).first()

    if not post_db:
        raise HTTPException(detail='Мындай пост жок', status_code=400)

    db.commit()
    db.refresh(post_db)
    return {'message': 'пост озгорулду'}


@post_router.delete('/{post_id}', response_model=dict)
async def delete_post(post_id: int,
                          db: Session = Depends(get_db)):
    post_db = db.query(Post).filter(Post.id == post_id).first()

    if not post_id:
        raise HTTPException(detail='Мындай пост жок', status_code=400)

    db.delete(post_db)
    db.commit()
    return {'message': 'Пост удалить болду'}
