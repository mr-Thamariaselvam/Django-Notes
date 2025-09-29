from django.shortcuts import render
from .forms import UserForm
from .models import UserData
# Create your views here.
def home(request):
    if request.method == "POST":
        form = UserForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
    else:
        form =UserForm()
    return render(request,'fileuploads/home.html',{'form':form})

def server(request):
    data=UserData.objects.all()
    return render(request,'fileuploads/server.html',{'userdata':data})