from django.db import models

# Create your models here.

class Users(models.Model):
    name=models.CharField(max_length=80, verbose_name="Full Name")
    email=models.EmailField(max_length=100, verbose_name='Email')
    phone=models.CharField(max_length=12, verbose_name='Mobile')
    class GenderChoices(models.TextChoices):
        FEMALE = 'female', 'Female'
        MALE = 'male', 'Male'
        OTHER = 'other', 'Other'

    gender = models.CharField(
        max_length=10,
        choices=GenderChoices.choices,
        default=GenderChoices.FEMALE
    )
    dob=models.DateField(max_length=20, verbose_name='Date of Birth')
    password=models.CharField(max_length=50, verbose_name='Password')
    pimg = models.ImageField(upload_to="upload/", verbose_name='Image', null=True)
    address = models.TextField(max_length=300, verbose_name='Address', null=True)
    city = models.CharField(max_length=100, verbose_name='City', null=True)
    about = models.TextField(max_length=300, verbose_name='About', null=True)

    def __str__(self):
        return "users"

    class Meta:
        db_table="users"

