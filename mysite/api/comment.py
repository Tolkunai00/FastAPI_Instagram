from mysite.database.models import Comment
from mysite.database.schema import CommentOutSchema, CommentInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List


comment_router = APIRouter(prefix='/comment', tags=['Comment CRUD'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@comment_router.post('/', response_model=CommentOutSchema)
async def create_comment(comment: CommentInputSchema,
                          db: Session = Depends(get_db)):
    comment_db = Comment(**comment.dict())
    db.add(comment_db)
    db.commit()
    db.refresh(comment_db)
    return comment_db


@comment_router.get('/', response_model=List[CommentOutSchema])
async def list_comment(db: Session = Depends(get_db)):
    return db.query(Comment).all()


@comment_router.get('/{comment_id}', response_model=CommentOutSchema)
async def detail_comment(comment_id: int,
                          db: Session = Depends(get_db)):
    comment = db.query(Comment).filter(Comment.id==comment_id).first()

    if not comment:
        raise HTTPException(detail='Мындай коментарий жок', status_code=400)
    return comment


@comment_router.put('/{comment_id}', response_model=dict)
async def update_comment(comment_id: int,
                          comment: CommentInputSchema,
                          db: Session = Depends(get_db)):
    comment_db = db.query(Comment).filter(Comment.id == comment_id).first()

    if not comment_db:
        raise HTTPException(detail='Мындай коментарий жок', status_code=400)


    db.commit()
    db.refresh(comment_db)
    return {'message': 'коментарий озгорулду'}


@comment_router.delete('/{comment_id}', response_model=dict)
async def delete_comment(comment_id: int,
                          db: Session = Depends(get_db)):
    comment_id = db.query(Comment).filter(Comment.id == comment_id).first()

    if not comment_id:
        raise HTTPException(detail='Мындай коментарий жок', status_code=400)


    db.delete(comment_id)
    db.commit()
    return {'message': 'Коментарий удалить болду'}


