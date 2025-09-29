from django.shortcuts import render,HttpResponseRedirect,HttpResponse
from .forms import TeachersForm
from .models import Teacher

# Create your views here.
# def home(request):
#     if request.method == 'POST':
#         form = TeachersForm(request.POST)
#         if form.is_valid():
#             name= form.cleaned_data['Name']
#             email= form.cleaned_data['Email']
#             phno= form.cleaned_data['Phone_number']
#             bio= form.cleaned_data['bio']
#             Teacher.objects.create(name=name,email=email,phno=phno,boi=bio)
#             return HttpResponseRedirect('/teacher/thankyou/')
#     else:
#         form=TeachersForm()
#     return render(request,'teacher/home.html',{'form':form})

# def thankyou(request):
#     return HttpResponse("Form Submmited")

# def alldata(request):
#     alldata=Teacher.objects.all()
#     return render(request,'teacher/alldata.html',{'teachers':alldata})

# def update(request,id):
#     data=Teacher.objects.get(id=id)
#     if request.method == 'POST':
#         form = TeachersForm(request.POST)
#         if form.is_valid():
#             data.name=form.cleaned_data['Name']
#             data.email=form.cleaned_data['Email']
#             data.phno= form.cleaned_data['Phone_number']
#             data.boi=form.cleaned_data['bio']
#             data.save()
#             return HttpResponseRedirect('/teacher/alldata/')
#     else:
#         form=TeachersForm(initial={"Name":data.name,"Email":data.email,"Phone_number":data.phno,"bio":data.boi})
#     return render(request,'teacher/update.html',{'form':form})

# def delete(request,id):
#     data=Teacher.objects.get(id=id)
#     if data:
#         if request.method == 'POST':
#             data.delete()
#             return HttpResponseRedirect('/teacher/alldata/')
#     else:
#         HttpResponse(f"No Data Found for IdNo: {id}")

#  for model forms 
def home(request):
    if request.method == 'POST':
        form = TeachersForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/teacher/thankyou/')
    else:
        form=TeachersForm()
    return render(request,'teacher/home.html',{'form':form})

def thankyou(request):
    return HttpResponse("Form Submmited")

def alldata(request):
    alldata=Teacher.objects.all()
    return render(request,'teacher/alldata.html',{'teachers':alldata})

def update(request,id):
    data=Teacher.objects.get(id=id)
    if request.method == 'POST':
        form = TeachersForm(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/teacher/alldata/')
    else:
        form=TeachersForm(instance=data)
    return render(request,'teacher/update.html',{'form':form})

def delete(request,id):
    data=Teacher.objects.get(id=id)
    if data:
        if request.method == 'POST':
            data.delete()
            return HttpResponseRedirect('/teacher/alldata/')
    else:
        HttpResponse(f"No Data Found for IdNo: {id}")

# wroking with cokkies

def set_cokkie(request):
    res=HttpResponse("Set Cookie")
    res.set_cookie("name",'TS')
    res.set_cookie("theme","light")
    return res

def get_cookie(request):
    theme=request.COOKIES.get("theme")
    res=HttpResponse("<h1>Get Cookie </h1>"+theme)
    return res

def update_cookie(request):
    res = HttpResponse("Update Cookie")
    res.set_cookie("name","Raja")
    return res

def delete_cookie(request):
    res=HttpResponse("delete cookie")
    res.delete_cookie("theme")
    return res
