from django.urls import path
from .views import *

urlpatterns = [

    path('home/', home, name='home'),
    path('addtion/', Addition.as_view(), name='addition'),
]


#http://127.0.0.1:8000/api/addtion/