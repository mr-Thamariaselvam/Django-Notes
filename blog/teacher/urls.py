from django.urls import path
from . import views
urlpatterns=[
    path('home/',views.home),
    path('thankyou/',views.thankyou),
    path('alldata/',views.alldata,name='alldata'),
    path('update/<int:id>/',views.update,name='update'),
    path('dalete/<int:id>/',views.delete,name='delete'),
    path('getc/',views.get_cookie,name='getcookie'),
    path('setc/',views.set_cokkie,name='setcookie'),
    path('updatec/',views.update_cookie,name='updatecookie'),
    path('deletec/',views.delete_cookie,name='')
]