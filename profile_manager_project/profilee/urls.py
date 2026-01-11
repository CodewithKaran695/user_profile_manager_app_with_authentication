
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from .import views
from django.contrib.auth import views as auth_views

app_name = 'profilee'

urlpatterns = [
    path('',views.profile_view,name='profile_view'),
    path('edit/',views.profile_edit,name='profile_edit')  
]

