from django.contrib import admin
from django.urls import path
from . import  views

app_name ='clothingsection'


urlpatterns = [
    path('',views.clothing,name='clothing'),
    path('new_clothing',views.new_clothing,name='new_clothing'),
    path('clothing_list',views.clothing_list,name='clothing_list'),
    path('clothing_edit/<int:id>',views.clothing_edit,name='clothing_edit'),
    path('clothing_edit_save',views.clothing_edit_save,name='clothing_edit_save'),
    path('clothing_delate',views.clothing_delate,name='clothing_delate'),
]