from django.contrib import admin
from django.urls import path
from . import  views

app_name ='promotion'


urlpatterns = [
    path('',views.promotion,name='promotion'),
    path('new_promotion',views.new_promotion,name='new_promotion'),
    path('promotion_list',views.promotion_list,name='promotion_list'),
    path('promotion_edit/<int:id>',views.promotion_edit,name='promotion_edit'),
    path('promotion_edit_save',views.promotion_edit_save,name='promotion_edit_save'),
    path('promotion_delate',views.promotion_delate,name='promotion_delate'),

]