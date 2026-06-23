from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text, Date, DateTime, Boolean, ForeignKey
from datetime import date, datetime
from typing import List, Optional


class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(50))
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    user_photo: Mapped[Optional[str]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    is_official: Mapped[bool] = mapped_column(Boolean, default=False)
    user_network: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    description: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    date_register: Mapped[date] = mapped_column(Date, default=date.today)


    follower_user: Mapped[List['Follow']] = relationship(back_populates='follower',
                                                            cascade='all, delete-orphan',
                                                            foreign_keys='Follow.follow_id')
    following_user: Mapped[List['Follow']] = relationship(back_populates='following',
                                                            cascade='all, delete-orphan',
                                                            foreign_keys='Follow.following_id')
    post_user: Mapped[List['Post']] = relationship(back_populates='user', cascade='all, delete-orphan')
    user_comment: Mapped[List['Comment']] = relationship(back_populates='user', cascade='all, delete-orphan')
    user_comment_like: Mapped[List['CommentLike']] = relationship(back_populates='user', cascade='all, delete-orphan')
    user_post_like: Mapped[List['PostLike']] = relationship(back_populates='post_like_user', cascade='all, delete-orphan')
    user_review: Mapped[List['Review']] = relationship(back_populates='review_user', cascade='all, delete-orphan')
    review_like_user: Mapped[List['ReviewLike']] = relationship(back_populates='user', cascade='all, delete-orphan')
    chat_profile: Mapped[List['Chat']] = relationship(back_populates='profile', cascade='all, delete-orphan')
    author_message: Mapped[List['Message']] = relationship(back_populates='author', cascade='all, delete-orphan')
    token_user: Mapped[List['RefreshToken']] = relationship(back_populates='user_token', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user_token: Mapped[UserProfile] = relationship(UserProfile, back_populates='token_user')

    def __str__(self):
        return f'Token {self.id}'


class Follow(Base):
    __tablename__ = 'follow'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    follow_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    following_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    create_at: Mapped[date] = mapped_column(Date, default=date.today)

    follower: Mapped[UserProfile] = relationship(
        UserProfile, back_populates='follower_user', foreign_keys=[follow_id]
    )
    following: Mapped[UserProfile] = relationship(UserProfile, back_populates='following_user', foreign_keys=[following_id])

    def __str__(self):
        return f'{self.follower.username}'


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String)

    post_city: Mapped[List['Post']] = relationship(back_populates='city', cascade='all, delete-orphan')

    def __str__(self):
        return self.city_name


class HashTag(Base):
    __tablename__ = 'hashtag'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hashtag_name: Mapped[int] = mapped_column(Integer)

    hashtag_post: Mapped[List['Post']] = relationship(back_populates='hashtag', cascade='all, delete-orphan')

    def __str__(self):
        return self.hashtag_name


class Post(Base):
    __tablename__ = 'post'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    hashtag_id: Mapped[int] = mapped_column(ForeignKey('hashtag.id'))
    description: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='post_user')
    city: Mapped[City] = relationship(City, back_populates='post_city')
    hashtag: Mapped[HashTag] = relationship(HashTag, back_populates='hashtag_post')
    post_content: Mapped[List['PostContent']] = relationship(back_populates='post', cascade='all, delete-orphan')
    post_comment: Mapped[List['Comment']] = relationship(back_populates='comment_post', cascade='all, delete-orphan')
    like_post: Mapped[List['PostLike']] = relationship(back_populates='post_like', cascade='all, delete-orphan')
    review_post: Mapped[List['Review']] = relationship(back_populates='post_review', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.user.username}'


class PostContent(Base):
    __tablename__ = 'post_content'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'))
    content: Mapped[str] = mapped_column(String)

    post: Mapped[Post] = relationship(Post, back_populates='post_content')

    def __str__(self):
        return self.content


class Comment(Base):
    __tablename__ = 'comment'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'))
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    text: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    comment_post: Mapped[Post] = relationship(Post, back_populates='post_comment')
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_comment')
    like_comment: Mapped[List['CommentLike']] = relationship(back_populates='comment', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.user.username}'


class CommentLike(Base):
    __tablename__ = 'comment_like'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    comment_id: Mapped[int] = mapped_column(ForeignKey('comment.id'))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_comment_like')
    comment: Mapped[Comment] = relationship(Comment, back_populates='like_comment')

    def __str__(self):
        return f'{self.user.username}'


class PostLike(Base):
    __tablename__ = 'post_like'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'))
    like: Mapped[bool] = mapped_column(Boolean, default=False)

    post_like_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_post_like')
    post_like: Mapped[Post] = relationship(Post, back_populates='like_post')

    def __str__(self):
        return f'{self.post_like_user.username}'


class Parent(Base):
    __tablename__ = 'parent'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    def __str__(self):
        return f'Parent {self.id}'


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    parent_id: Mapped[int] = mapped_column(ForeignKey('parent.id'))
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'))
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    comment: Mapped[str] = mapped_column(Text)
    create_date: Mapped[date] = mapped_column(Date, default=date.today)

    post_review: Mapped[Post] = relationship(Post, back_populates='review_post')
    review_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_review')
    review_like: Mapped[List['ReviewLike']] = relationship(back_populates='review', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.review_user.username}'


class ReviewLike(Base):
    __tablename__ = 'review_like'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    review_id: Mapped[int] = mapped_column(ForeignKey('review.id'))
    users_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    like: Mapped[bool] = mapped_column(Boolean, default=False)

    review: Mapped[Review] = relationship(Review, back_populates='review_like')
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='review_like_user')

    def __str__(self):
        return f'{self.user.username}'


class Chat(Base):
    __tablename__ = 'chat'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    person_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    created_date: Mapped[date] = mapped_column(Date, default=date.today)

    profile: Mapped[UserProfile] = relationship(UserProfile, back_populates='chat_profile')
    chat_message: Mapped[List['Message']] = relationship(back_populates='chat', cascade='all, delete-orphan')

    def __str__(self):
        return f'Chat {self.id}'


class Message(Base):
    __tablename__ = 'message'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    chat_id: Mapped[int] = mapped_column(ForeignKey('chat.id'))
    author_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    video: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    created_date: Mapped[date] = mapped_column(Date, default=date.today)

    chat: Mapped[Chat] = relationship(Chat, back_populates='chat_message')
    author: Mapped[UserProfile] = relationship(UserProfile, back_populates='author_message')

    def __str__(self):
        return f'{self.author.username}'
