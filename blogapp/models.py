from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User
# Create your models here.

class Blog(models.Model):
    STATUS_CHOICES=(
        ('draft','Draft'),
        ('published','Published'),
    )
    title=models.CharField(max_length=200)
    slug=models.SlugField(max_length=200,unique=True,null=True)
    author=models.CharField(max_length=100)
    category=models.CharField(max_length=100)
    content=models.TextField()


    image=models.ImageField(upload_to='blog_images/',blank=True,null=True)

    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='draft')

    created_at=models.DateTimeField(auto_now_add=True)

    updated_at=models.DateTimeField(auto_now_add=True)


    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.title)
        super().save(*args,**kwargs)


def __str__(self):
    return self.title



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='profiles/', blank=True, null=True)