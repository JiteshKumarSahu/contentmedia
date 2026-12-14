from django.db import models
from account.models import Users
# Create your models here.



class Post(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE)
    caption = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "Post"

    class Meta:
            db_table="Post"
    



class Likes(models.Model):
     user = models.ForeignKey(Users, on_delete=models.CASCADE, related_name='userlike')
     post = models.ForeignKey(Post, on_delete=models.CASCADE,related_name='userpostlike')
     created_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
          return "Likes"
     class Meta:
          db_table="Likes"


class Comments(models.Model):
     user = models.ForeignKey(Users, on_delete=models.CASCADE, related_name='usercomment')
     post = models.ForeignKey(Post, on_delete=models.CASCADE,related_name='comments')
     statement = models.TextField(max_length=200,blank=False)
     created_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
          return "Comments"
     class Meta:
          db_table="Comments"
