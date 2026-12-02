from django.urls import path
from .import views
urlpatterns=[
    path("allposts",views.blogposts),
    path("",views.homepage),
    
    path("allposts/<abc>",views.blog_post),

]

#telling django that if a request is made to the url/blogs  then call views.blogs from the views.py
#projects.com/app1/blogs

