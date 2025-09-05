from django.db import models
from django.contrib.auth import get_user_model
from django.contrib.auth.models import BaseUserManager,AbstractBaseUser,PermissionsMixin


class Movie(models.Model):
    name=models.CharField(max_length=150)
    year=models.IntegerField()
    photo=models.ImageField(upload_to='photos/%Y/%m/%d', null=True,blank=True)
    genre=models.CharField(max_length=50)
    actor=models.ManyToManyField('Actor')
    def __str__(self):
        return self.name
class Actor(models.Model):
    name=models.CharField(max_length=150)
    birthdate=models.DateField()

    def __str__(self):
        return self.name

class CommitMovie(models.Model):
    title=models.TextField()
    movie=models.ForeignKey(Movie,on_delete=models.CASCADE)
    # author=models.ForeignKey(on_delete=models.CASCADE)
    create_ed=models.DateField(auto_now_add=True)
    update_ed=models.DateTimeField(auto_now=True)

class CustomUserManager(BaseUserManager):
    def create_user(self,username,password=None, **extra_fields):
        if not username:
            raise ValueError('Username kiritilishi shart')
        user=self.model(username=username,**extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self,username,password,**extrafields):
        extra_fields.setdefault('is_admin',True)
        extra_fields.setdefault('is_staff',True)

        if extra_fields.get('is_admin') is not True:
            raise ValueError('Superuser is_admin=True bolishi kerak!')

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser is_staff=True bolishi kerak!')
        return self.create_user(username,password,**extrafields)

class User(AbstractBaseUser,PermissionsMixin):
    username=models.CharField(max_length=50,unique=True)
    email=models.EmailField(unique=True,null=True,blank=True)
    is_admin=models.BooleanField(default=False)
    is_staff=models.BooleanField(default=False)
    is_active=models.BooleanField(default=True)
    is_student=models.BooleanField(default=False)
    is_teaher=models.BooleanField(default=False)

    objects=CustomUserManager()

    USERNAME_FIELD='username'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.username

    @property
    def is_superuser(self):
        return self.is_admin


# Create your models here.
