from django.urls import path
from .import views

urlpatterns = [
    path('',views.index, name='index'),
    path('registration/',views.registration, name='registration'),
    path('register/',views.signuppage, name='register'),
    path('signin/',views.signinpage, name='signinpage'),
    path('signout/',views.signout, name='signout'),
    path('profile/',views.profileview, name='profileview'),
    path('profileupdate/', views.profileupdate, name='profileupdate'),
    path('profileimageupdate/', views.profileimageupdate, name='profileimageupdate' ),
    path('myposts/', views.myposts, name='myposts'),
]