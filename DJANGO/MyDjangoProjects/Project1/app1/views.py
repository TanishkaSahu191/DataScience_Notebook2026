from django.shortcuts import render
#importing http response
from django.http import HttpResponse
# Create your views here.

def blogs(request):
    return  HttpResponse("My blog data!") 

#response to be returned from where the response came

#we have created the view but the django does not know when to call this view

#telling django when to call this
#go to urls.py