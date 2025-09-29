from django.shortcuts import render,get_object_or_404
from .models import Post,Tag

from django.core.paginator import Paginator

from .forms import CommentForm
from django.http import HttpResponseRedirect
from django.urls import reverse

from django.db.models import Q

# Create your views here.
def home(request):
    posts=Post.objects.all().order_by('-id')
    paginator=Paginator(posts,4,orphans=2)
    page_number=request.GET.get('p',1)
    paginator_obj=paginator.get_page(page_number)
    return render(request,'posts/index.html',context={'posts':paginator_obj,'total':posts.count()}) # context is used to pass the data to the templates. it must be as dictnory i.e key value pairs.

def post(request,id):
  post=get_object_or_404(Post,id=id)
  if request.method == 'POST':
     form=CommentForm(request.POST)
     if form.is_valid():
        commnet=form.save(commit=False)
        commnet.post=post
        commnet.user=request.user
        commnet.save()
        posturl=reverse('post',args=[id])
        return HttpResponseRedirect(posturl)
  else:
     form = CommentForm()
  return render(request,'posts/post.html',{'post_dict':post,'form':form,'comments':post.comment_set.all()})

def Tags(request,id):
   tag=Tag.objects.get(id=id)
   posts=tag.post_set.all()
   paginator=Paginator(posts,4,orphans=2)
   page_number=request.GET.get('p',1)
   paginator_obj=paginator.get_page(page_number)
   return render(request,'posts/tag.html',{'posts':paginator_obj,'total':posts.count()})

def search(request):
   query=request.GET.get('query')
   posts = Post.objects.filter(Q(post_title__icontains=query)|Q(post_content__icontains=query)).order_by('-id')
   paginator=Paginator(posts,4)
   page_number=request.GET.get('p',1)
   paginator_obj=paginator.get_page(page_number)
   return render(request,'posts/search.html',{'posts':paginator_obj,'query':query,'total':posts.count()})