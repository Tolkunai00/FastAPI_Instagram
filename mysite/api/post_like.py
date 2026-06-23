from mysite.database.models import PostLike
from mysite.database.schema import PostLikeOutSchema, PostLikeInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List


post_like_router = APIRouter(prefix='/post_like', tags=['PostLike CRUD'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@post_like_router.post('/', response_model=PostLikeOutSchema)
async def create_post_like(post_like: PostLikeInputSchema,
                          db: Session = Depends(get_db)):
    post_like_db = PostLike(**post_like.dict())
    db.add(post_like_db)
    db.commit()
    db.refresh(post_like_db)
    return post_like_db


@post_like_router.get('/', response_model=List[PostLikeOutSchema])
async def list_post_like(db: Session = Depends(get_db)):
    return db.query(PostLike).all()


@post_like_router.get('/{post_like_id}', response_model=PostLikeOutSchema)
async def detail_post_like(post_like_id: int,
                          db: Session = Depends(get_db)):
    post_like_db = db.query(PostLike).filter(PostLike.id==post_like_id).first()

    if not post_like_db:
        raise HTTPException(detail='Мындай пост лайк жок', status_code=400)
    return post_like_db


@post_like_router.put('/{post_like_id}', response_model=dict)
async def create_post_like(post_like_id: int,
                          post_like: PostLikeInputSchema,
                          db: Session = Depends(get_db)):
    post_like_db = db.query(PostLike).filter(PostLike.id == post_like_id).first()

    if not post_like_db:
        raise HTTPException(detail='Мындай пост лайк жок', status_code=400)

    db.commit()
    db.refresh(post_like_db)
    return {'message': 'Пост лайк озгорулду'}


@post_like_router.delete('/{post_like_id}', response_model=dict)
async def delete_post_like(post_like_id: int,
                          db: Session = Depends(get_db)):
    post_like_db = db.query(PostLike).filter(PostLike.id == post_like_id).first()

    if not post_like_db:
        raise HTTPException(detail='Мындай пост лайк жок', status_code=400)


    db.delete(post_like_db)
    db.commit()
    return {'message': 'Пост лайк удалить болду'}


