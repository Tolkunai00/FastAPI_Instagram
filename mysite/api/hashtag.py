from mysite.database.models import HashTag
from mysite.database.schema import HashTagOutSchema, HashTagInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List

hashtag_router = APIRouter(prefix='/hashtag', tags=['Hashtag CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@hashtag_router.post('/', response_model=HashTagOutSchema)
async def create_hashtag(hashtag: HashTagInputSchema,
                         db: Session = Depends(get_db)):
    hashtag_db = HashTag(**hashtag.dict())
    db.add(hashtag_db)
    db.commit()
    db.refresh(hashtag_db)
    return hashtag_db


@hashtag_router.get('/', response_model=List[HashTagOutSchema])
async def list_hashtag(db: Session = Depends(get_db)):
    hashtag_db = db.query(HashTag).all()

    if not hashtag_db:
        raise HTTPException(detail='Мындай hashtag жок', status_code=400)
    return hashtag_db


@hashtag_router.get('/{hashtag_id}', response_model=HashTagOutSchema)
async def detail_hashtag(hashtag_id: int,
                         db: Session = Depends(get_db)):
    hashtag_db = db.query(HashTag).filter(HashTag.id == hashtag_id).first()

    if not hashtag_db:
        raise HTTPException(detail='Мындай hashtag жок', status_code=400)
    return hashtag_db


@hashtag_router.put('/{hashtag_id}', response_model=dict)
async def update_hashtag(hashtag_id: int,
                         hashtag: HashTagInputSchema,
                         db: Session = Depends(get_db)):
    hashtag_db = db.query(HashTag).filter(HashTag.id == hashtag_id).first()

    if not hashtag_db:
        raise HTTPException(detail='Мындай hashtag жок', status_code=400)

    db.commit()
    db.refresh(hashtag_db)
    return {'message': 'hashtag озгорулду'}


@hashtag_router.delete('/{hashtag_id}', response_model=dict)
async def delete_hashtag(hashtag_id: int,
                         db: Session = Depends(get_db)):
    hashtag_db = db.query(HashTag).filter(HashTag.id == hashtag_id).first()

    if not hashtag_db:
        raise HTTPException(detail='Мындай hashtag жок', status_code=400)

    db.commit()
    db.refresh(hashtag_db)
    return {'message': 'hashtag удфалить болду'}
