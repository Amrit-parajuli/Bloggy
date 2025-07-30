from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from datetime import datetime, date
from cloudinary.models import CloudinaryField
from ckeditor.fields import RichTextField
# Create(models.Model):
class categories(models.Model):
    create_categoriesies= models.CharField(max_length=255, default= "coding")
    
    def __str__(self): 
        return self.create_categoriesies
    def get_absolute_url(self):
        #return reverse("article-detail", args=(str(self.id)))
        return reverse("home")
class profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField()
    profile_image= models.ImageField(null=True, blank=True, upload_to="profile_images/")
    facebook = models.CharField(max_length=255, null=True, blank=True)
    twitter = models.CharField(max_length=255, null=True, blank=True)
    linkedin = models.CharField(max_length=255, null=True, blank=True)
    instagram = models.CharField(max_length=255, null=True, blank=True)
    def __str__(self):
        return str(self.user) 
    def get_absolute_url(self):
        #return reverse("article-detail", args=(str(self.id)))
        return reverse("home") 

class post(models.Model): 
    title= models.CharField(max_length=255)
    image= models.ImageField(null=True, blank=True, upload_to= "images/")
    author= models.ForeignKey(User, on_delete=models.CASCADE)
    body= RichTextField(blank=True, null=True)
    post_date= models.DateField(auto_now_add=True)
    categories= models.CharField(max_length=255, default='coding')
    snippet = models.CharField(max_length=255 )
    like= models.ManyToManyField(User, related_name='blogpost', blank=True)
    
    def total_likes(self):
        return self.like.count()
    def __str__(self): 
        return self.title + '  |  ' + str(self.author)
    def get_absolute_url(self):
        #return reverse("article-detail", args=(str(self.id)))
        return reverse("home")
class Comment(models.Model):
    Post= models.ForeignKey(post, related_name="comments", on_delete=models.CASCADE)
    name= models.CharField(max_length=255)
    body= models.TextField()
    date_added= models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return '%s - %s' % (self.Post.title, self.name)