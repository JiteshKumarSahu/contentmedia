from django.shortcuts import render,redirect
from account.models import Users
from .models import Post,Likes,Comments
# Create your views here.
def addpost(request):
    if request.method == 'POST':
        caption = request.POST.get('caption')
        image = request.FILES.get('postimage')
        userid= request.session.get('userid')
        user=Users.objects.get(id=userid)
        post= Post(user=user, caption=caption, image=image)
        post.save()
        return redirect('index')
    else:
         return redirect('index')

def likepost(request, id):
    if request.method == 'POST':
        post= Post.objects.get(id=id)
        userid=request.session.get('userid')
        user= Users.objects.get(id=userid)
        likes = Likes(post=post, user=user)
        likes.save()
        return redirect('index')
    else:
        return redirect('index')

def addcomment(request,id):
    if request.method == 'POST':
        post= Post.objects.get(id=id)
        userid=request.session.get('userid')
        user=Users.objects.get(id=userid)
        statement= request.POST.get('statement')
        comment=Comments(user=user, post=post, statement=statement)
        comment.save()
        return redirect('index')
    else:
        return redirect('index')