from django.urls import path
from .import views

urlpatterns = [
    path('friendlist/',views.friendlist,name='friendlist'),
    path('canclerequest/int:<id>/',views.canclerequest, name='canclerequest'),
    path('addfriend/int:<id>/', views.addfriend, name='addfriend'),
    
]