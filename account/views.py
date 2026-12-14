from django.shortcuts import render,redirect
from .models import *
import re
from django.contrib import auth, messages, sessions
from datetime import datetime
from userposts.models import Post
from django.db.models import Count
# Create your views here.

def index(request):
    if request.session.get('userid'):
        posts= Post.objects.all().order_by('-created_at')[:5].annotate(total_likes = Count('userpostlike'))
        user= Users.objects.get(id= request.session.get('userid'))
        return render(request,'index.html',{'posts':posts, 'user':user})
    else:
        return render(request, 'index.html')

def registration(request):
    return render(request,'registration.html')

def myposts(request):
    if request.session.get('userid'):
        user=Users.objects.get(id=request.session.get('userid'))
        myposts=Post.objects.filter(user=user).order_by('-created_at')
        return render(request, 'myposts.html',{'posts':myposts, 'user':user})
    else:
        return render(request,'Error 404 Not Found')

def signuppage(request):
    if request.method == "POST":
        uname= request.POST['firstname']+ request.POST['lastname']
        email = request.POST['email']
        phone=request.POST['number']
        dob=request.POST['dob']
        gender=request.POST['gender']
        password=request.POST['password']
        
        try:
            user=Users.objects.get(email=email)
            messages.warning(request,"Your Email-ID Already Registred") 
            return render(request,'registration.html')
        except:
            user=Users.objects.create(name=uname,email=email,phone=phone,dob=dob,gender=gender,password=password)
            user.save()
            return render(request,'index.html')
    else:
        return render(request, 'registration.html')

def signinpage(request):
    if request.method == "POST":
        email=request.POST['email']
        password=request.POST['password']
        user=Users.objects.filter(email=email, password=password).first()
        if user is not None:
            request.session['username']=user.name
            request.session['userid']=user.id
            posts= Post.objects.all().order_by('-created_at')[:5]
            return render(request, 'index.html', {'message':'Sucessfully login ','user':user, 'posts':posts})
        else:
            return render('index.html', {'message':"User Dose Not Exists"})
    else:
        return redirect('index')

def signout(request):
    request.session.flush()
    return redirect('index')

def profileview(request):
    user=Users.objects.get(name=request.session['username'])
    return render(request, 'profile.html',{'user':user})

def profileupdate(request):
    if request.method == "POST":
        name=request.POST['username']
        email=request.POST['usermail']
        dob=request.POST['userdob']
        if dob:
            dob = datetime.strptime(dob, '%Y-%m-%d').date()

        address= request.POST['useraddress']
        city= request.POST['usercity']
        about= request.POST['userabout']
        Users.objects.filter(id=request.session['userid']).update(name=name,email=email,dob=dob,address=address,city=city,about=about)
        posts=Post.objects.all().order_by('-created_at')[:5]
        user=Users.objects.get(id=request.session['userid'])
        return render(request, 'index.html', {'message': 'User Profile Updated Sucessfully', 'posts':posts, 'user':user})
    else:
        return render(request,'index.html',{'message':'User Profile Dose not Update', 'posts':posts, 'user':user})         


def profileimageupdate(request):
    if request.method == "POST":
        user = Users.objects.get(id=request.session['userid'])
        if 'userpimg' in request.FILES:
             user.pimg = request.FILES.get('userpimg')
             user.save()
             posts=Post.objects.all().order_by('-created_at')[:5]
             return render(request, 'index.html', {'message':'Profile Image Updated Successfully...','posts':posts, 'user':user})

        else:
            return render(request,'index.html',{'message':'Profile image not update', 'posts':posts,'user':user})
    else:
        return render(request,'index.html',{'message':'Profile image not update', 'posts':posts, 'user':user})