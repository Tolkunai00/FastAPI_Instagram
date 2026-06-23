from mysite.database.models import (UserProfile, RefreshToken, Follow, City, HashTag, Post,
                                    PostContent, Comment, CommentLike, PostLike, Review, ReviewLike, Chat, Message)
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.token]

class FollowAdmin(ModelView, model=Follow):
    column_list = [Follow.follow_id]

class CityAdmin(ModelView, model=City):
    column_list = [City.city_name]

class HashTagAdmin(ModelView, model=HashTag):
    column_list = [HashTag.hashtag_name]

class PostAdmin(ModelView, model=Post):
    column_list = [Post.user_id]

class PostContentAdmin(ModelView, model=PostContent):
    column_list = [PostContent.content]

class CommentAdmin(ModelView, model=Comment):
    column_list = [Comment.post_id]

class CommentLikeAdmin(ModelView, model=CommentLike):
    column_list = [CommentLike.user_id]

class PostLikeAdmin(ModelView, model=PostLike):
    column_list = [PostLike.post_id]

class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.post_id]

class ReviewLikeAdmin(ModelView, model=ReviewLike):
    column_list = [ReviewLike.review_id]

class ChatAdmin(ModelView, model=Chat):
    column_list = [Chat.person_id]

class MessageAdmin(ModelView, model=Message):
    column_list = [Message.chat_id]




