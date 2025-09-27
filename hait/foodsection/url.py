from django.contrib import admin
from django.urls import path
from . import  views

app_name ='foodsection'


urlpatterns = [
    path('',views.food,name='food'),
    path('new_food',views.new_food,name='new_food'),
    path('food_list',views.food_list,name='food_list'),
    path('food_edit/<int:id>',views.food_edit,name='food_edit'),
    path('food_edit_save',views.food_edit_save,name='food_edit_save'),
    path('food_delate',views.food_delate,name='food_delate'),

]