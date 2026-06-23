from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine
from .views import (UserProfileAdmin, RefreshTokenAdmin, FollowAdmin, CityAdmin, HashTagAdmin, PostAdmin, PostContentAdmin,
                    CommentAdmin, CommentLikeAdmin, PostLikeAdmin, ReviewAdmin, ReviewLikeAdmin, ChatAdmin, MessageAdmin)

def setup_admin(my_site: FastAPI):
    admin = Admin(my_site, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(RefreshTokenAdmin)
    admin.add_view(FollowAdmin)
    admin.add_view(CommentAdmin)
    admin.add_view(ChatAdmin)
    admin.add_view(CityAdmin)
    admin.add_view(HashTagAdmin)
    admin.add_view(PostAdmin)
    admin.add_view(PostContentAdmin)
    admin.add_view(CommentLikeAdmin)
    admin.add_view(PostLikeAdmin)
    admin.add_view(ReviewAdmin)
    admin.add_view(ReviewLikeAdmin)
    admin.add_view(MessageAdmin)