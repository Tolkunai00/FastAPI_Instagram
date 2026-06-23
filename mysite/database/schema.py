from datetime import date, datetime
from pydantic import BaseModel, EmailStr
from typing import Optional


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email:  EmailStr
    password: str
    user_photo: Optional[str]
    phone_number: Optional[str]
    age: int
    is_official: bool
    user_network: Optional[str]
    description: Optional[str]
    date_register: date

class UserProfileLoginSchema(BaseModel):
    username: str
    password: str

class RefreshTokenSchema(BaseModel):
    id: int
    user_id: int
    token: str
    created_date: datetime

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email:  EmailStr
    user_photo: Optional[str]
    phone_number: Optional[str]
    age: int
    is_official: bool
    user_network: Optional[str]
    description: Optional[str]

class FollowInputSchema(BaseModel):
    follow_id: int
    following_id: int

class FollowOutSchema(BaseModel):
    id: int
    follow_id: int
    following_id: int
    create_at: date

class CityInputSchema(BaseModel):
    city_name: str

class CityOutSchema(BaseModel):
    id: int
    city_name: str

class HashTagInputSchema(BaseModel):
    hashtag_name: int

class HashTagOutSchema(BaseModel):
    id: int
    hashtag_name: int

class PostInputSchema(BaseModel):
    user_id: int
    city_id: int
    hashtag_id: int
    description: str

class PostOutSchema(BaseModel):
    id: int
    user_id: int
    city_id: int
    hashtag_id: int
    description: str
    created_date: datetime

class PostContentInputSchema(BaseModel):
    post_id: int
    content: int

class PostContentOutSchema(BaseModel):
    id: int
    post_id: int
    content: int

class CommentInputSchema(BaseModel):
    post_id: int
    user_id: int
    text: str

class CommentOutSchema(BaseModel):
    id: int
    post_id: int
    user_id: int
    text: str
    created_at: datetime

class CommentLikeInputSchema(BaseModel):
    user_id: int
    comment_id: int

class CommentLikeOutSchema(BaseModel):
    id: int
    user_id: int
    comment_id: int
    created_at: datetime

class PostLikeInputSchema(BaseModel):
    user_id: int
    post_id: int
    like: bool

class PostLikeOutSchema(BaseModel):
    id: int
    user_id: int
    post_id: int
    like: bool

class ReviewInputSchema(BaseModel):
    post_id: int
    user_id: int
    comment: str

class ReviewOutSchema(BaseModel):
    id: int
    post_id: int
    user_id: int
    comment: str
    create_date: date

class ReviewLikeInputSchema(BaseModel):
    review_id: int
    users_id: int
    like: bool

class ReviewLikeOutSchema(BaseModel):
    id: int
    review_id: int
    users_id: int
    like: bool

class ChatInputSchema(BaseModel):
    person_id: int

class ChatOutSchema(BaseModel):
    id: int
    person_id: int
    created_date: date

class MessageInputSchema(BaseModel):
    chat_id: int
    author_id: int
    image: Optional[str]
    text: Optional[str]
    video: Optional[str]

class MessageOutSchema(BaseModel):
    id: int
    chat_id: int
    author_id: int
    image: Optional[str]
    text: Optional[str]
    video: Optional[str]
    created_date: date