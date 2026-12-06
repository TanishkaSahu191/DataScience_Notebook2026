from django.shortcuts import render
#importing http response
from django.http import HttpResponse,HttpResponseNotFound
# Create your views here.
from django.template.loader import render_to_string
def homepage(request):
    res_data=render_to_string("blogs/index.html")
    return  HttpResponse(res_data)

def python_intro(request):
    return  HttpResponse("blogs about python language")

def django_basic(request):
    return  HttpResponse("Blogs about django")
def blogposts(request):
    return  HttpResponse("blog posts!")

def python_oops(request):
    return HttpResponse("Python and oops here..")
#response to be returned from where the response came

#we have created the view but the django does not know when to call this view

#telling django when to call this
#go to urls.py


def blog_post(request,abc):
    if abc=="python-oops":
        res="this is python oops post"
    elif abc=="django-basic":
        res="this is django post"
    else:
        return HttpResponseNotFound("Blog not found")

    return HttpResponse(res)

def blog_post(request,abc):
    if abc==1:
        res="this is python oops post"
    elif abc==2:
        res="this is django post"
    else:
        return HttpResponseNotFound("Blog not found")

    return HttpResponse(res)