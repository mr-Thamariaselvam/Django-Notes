from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def set_session(request):
    request.session['name']='Rahul'
    request.session['fathername']='god'
    return HttpResponse("<h1>session is seted</h1>")

def get_session(request):
    name=request.session['name']
    fname=request.session['fathername']
    return HttpResponse(f'<h1>Getting Seesion Data </h1><div>{name}</div><div>{fname}</div>')

def update_session(request):
    request.session['name']='TS'
    request.session['fathername']='chinnaraj'
    name=request.session['name']
    fname=request.session['fathername']
    return HttpResponse(f'<h1>update Seesion Data </h1><div>{name}</div><div>{fname}</div>')

def delete_session(request):
    request.session.flush()
    return HttpResponse("<h1>session is deleted</h1>")