from django.db import models
from django.contrib.auth.models import AbstractUser
import reverse

class User(AbstractUser):
    #abstract user is a django library for user contains full_name,last_name,email,username
    #password automatically
    bio = models.CharField(max_length=200,blank=True)

    def __str__(self):
        return self.username


# class Post(models.Model):
#     author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts") #one post have only one author but one author can create  multiple post
#     title = models.CharField(max_length=200)
#     body = models.TextField()
#     published = models.BooleanField(default=True)

#     # Many-to-many: a user can like/save many posts, and a post can be liked/saved by many users.
#     likes = models.ManyToManyField(User, blank=True, related_name="liked_posts")
#     bookmarks = models.ManyToManyField(User, blank=True, related_name="saved_posts")

#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     class Meta:
#         ordering = ["-created_at"]  # newest first

#     def __str__(self):
#         return self.title

#     def get_absolute_url(self):
#         return reverse("post_detail", args=[self.pk])

