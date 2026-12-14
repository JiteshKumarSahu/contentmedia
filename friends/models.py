from django.db import models
from account.models import Users
# Create your models here.

class FriendList(models.Model):

    user = models.ForeignKey(
        Users,
        on_delete=models.CASCADE,
        related_name='my_friends'
    )

    friend = models.ForeignKey(
        Users,
        on_delete=models.CASCADE,
        related_name='friend_of'
    )
    request = models.BooleanField()
    accept = models.BooleanField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'friend')

    def __str__(self):
        return f"{self.user.name} - {self.friend.name}"