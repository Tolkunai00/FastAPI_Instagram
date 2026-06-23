from sqlalchemy.util import methods_equivalent

from mysite.database.db import SessionLocal
from mysite.database.schema import MessageOutSchema, MessageInputSchema
from mysite.database.models import Message
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List

message_router = APIRouter(prefix='/message', tags=['Message CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@message_router.post('/', response_model=MessageOutSchema)
async def create_message(message: MessageInputSchema,
                         db: Session = Depends(get_db)):
    message_db = Message(**message.dict())
    return message_db


@message_router.get('/', response_model=List[MessageOutSchema])
async def list_message(db: Session = Depends(get_db)):
    message_db =db.query(Message).all()
    return message_db


@message_router.get('/{message_id}', response_model=MessageOutSchema)
async def detail_message(message_id: int,
                         db: Session = Depends(get_db)):
    message_db = db.query(Message).filter(Message.id == message_id).first()

    if not message_db:
        raise HTTPException(detail='Мындай сообщение жок', status_code=400)
    return message_db


@message_router.put('/{message_id}', response_model=dict)
async def update_message(message_id: int,
                         message: MessageInputSchema,
                         db: Session = Depends(get_db)):
    massage_db = db.query(Message).filter(Message.id == message_id).first()

    if not massage_db:
        raise HTTPException(detail='Мындай сообщение жок', status_code=400)
    db.commit()
    db.refresh(massage_db)
    return {'message': 'Сообщение озгоулду'}


@message_router.delete('/{message_id', response_model=dict)
async def delete_message(message_id: int,
                         db: Session = Depends(get_db)):
    message_db = db.query(Message).filter(Message.id == message_id).first()

    if not message_db:
        raise HTTPException(detail='Мындай сообщение жок', status_code=400)
    db.delete(message_db)
    db.commit()
    return {'message': 'Сообщение удалить болду'}
























