from django.contrib import admin
from django.urls import path
from . import  views

app_name ='publicwork'


urlpatterns = [
    path('',views.publicwork,name='publicwork'),
    path('new_publicwork',views.new_publicwork,name='new_publicwork'),
    path('publicwork_list',views.publicwork_list,name='publicwork_list'),
    path('publicwork_edit/<int:id>',views.publicwork_edit,name='publicwork_edit'),
    path('publicwork_edit_save',views.publicwork_edit_save,name='publicwork_edit_save'),
    path('publicwork_delate',views.publicwork_delate,name='publicwork_delate'),

]