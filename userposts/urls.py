

from django.urls import path
from . import views

urlpatterns = [
    path('addpost/', views.addpost, name='addpost'),
    path('like_post/int:<id>/', views.likepost, name='like_post'),
    path('add_comment/int:<id>', views.addcomment, name='add_comment'),
]