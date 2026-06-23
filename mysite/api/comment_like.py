from mysite.database.models import CommentLike
from mysite.database.schema import CommentLikeOutSchema, CommentLikeInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List


comment_like_router = APIRouter(prefix='/comment_like', tags=['CommentLike CRUD'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@comment_like_router.post('/', response_model=CommentLikeOutSchema)
async def create_comment_like(comment_like: CommentLikeInputSchema,
                          db: Session = Depends(get_db)):
    comment_like_db = CommentLike(**comment_like.dict())
    db.add(comment_like)
    db.commit()
    db.refresh(comment_like)
    return comment_like


@comment_like_router.get('/', response_model=List[CommentLikeOutSchema])
async def list_comment_like(db: Session = Depends(get_db)):
    return db.query(CommentLike).all()


@comment_like_router.get('/{comment_like_id}', response_model=CommentLikeOutSchema)
async def detail_comment_like(comment_id: int,
                          db: Session = Depends(get_db)):
    comment_like = db.query(CommentLike).filter(CommentLike.id==comment_id).first()

    if not comment_like:
        raise HTTPException(detail='Мындай комент лайк жок', status_code=400)
    return comment_like


@comment_like_router.put('/{comment_like_id}', response_model=dict)
async def update_comment_like(comment_like_id: int,
                          comment_like: CommentLikeInputSchema,
                          db: Session = Depends(get_db)):
    comment_like_db = db.query(CommentLike).filter(CommentLike.id == comment_like_id).first()

    if not comment_like_db:
        raise HTTPException(detail='Мындай комен лайк жок', status_code=400)

    db.commit()
    db.refresh(comment_like_db)
    return {'message': 'категори озгорулду'}


@comment_like_router.delete('/{comment_like_id}', response_model=dict)
async def delete_comment_like(comment_like_id: int,
                          db: Session = Depends(get_db)):
    comment_like_db = db.query(CommentLike).filter(CommentLike.id == comment_like_id).first()

    if not comment_like_db:
        raise HTTPException(detail='Мындай комент лайк жок', status_code=400)


    db.delete(comment_like_db)
    db.commit()
    return {'message': 'Комент лайк удалить болду'}


