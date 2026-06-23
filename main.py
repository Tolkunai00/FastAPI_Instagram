from fastapi import FastAPI
import uvicorn
from mysite.api import (profile, follow, city, chat, comment, comment_like, hashtag, message,
                        post_like, post, post_content, review_like, review, auth)
from mysite.admin.setup import setup_admin

chat_app = FastAPI(title='Instagram Project')
chat_app.include_router(profile.profile_router)
chat_app.include_router(follow.follow_router)
chat_app.include_router(city.city_router)
chat_app.include_router(chat.chat_router)
chat_app.include_router(comment.comment_router)
chat_app.include_router(comment_like.comment_like_router)
chat_app.include_router(hashtag.hashtag_router)
chat_app.include_router(message.message_router)
chat_app.include_router(post.post_router)
chat_app.include_router(post_like.post_like_router)
chat_app.include_router(post_content.post_content_router)
chat_app.include_router(review.review_router)
chat_app.include_router(review_like.review_like_router)
chat_app.include_router(auth.auth_router)
setup_admin(chat_app)


if __name__ == '__main__':
    uvicorn.run(chat_app, host='127.0.0.1', port=8000)