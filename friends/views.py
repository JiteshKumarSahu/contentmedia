from django.shortcuts import render,redirect
from account.models import Users
from .models import FriendList
# Create your views here.
def friendlist(request):

    user=Users.objects.get(id= request.session['userid'])
    myfriends = FriendList.objects.filter(user=user)
    friends = Users.objects.exclude(
    id=request.session['userid']).exclude(friend_of__in = myfriends.values_list('friend_id',flat=True))
    return render(request,'friends.html', {'friends': friends, 'myfriends':myfriends})


def addfriend(request, id):
    current_user= Users.objects.get(id=request.session['userid'])
    friend = Users.objects.get(id=id)
    if current_user.id == friend.id:
        return redirect('friendlist')
    else:
        FriendList.objects.get_or_create(user=current_user, friend= friend, request=True)
        return redirect('friendlist')

def canclerequest(request,id):
    user=Users.objects.get(id=request.session['userid'])
    friend= Users.objects.get(id=id)
    FriendList.objects.filter(user=user, friend=friend).delete()
    return redirect('friendlist')