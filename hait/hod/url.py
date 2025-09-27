from django.contrib import admin
from django.urls import path
from . import  views,persone_views,person_wait_views

app_name ='hod'


urlpatterns = [
    path('',views.home,name='home'),


    path('background',views.background,name='background'),
    path('background_save',views.background_save,name='background_save'),
    path('background_list',views.background_list,name='background_list'),

    path('persone',persone_views.persone,name='persone'),
    path('persone_add',persone_views.persone_add,name='persone_add'),
    path('persone_list',persone_views.persone_list,name='persone_list'),
    path('every_persone/<int:id>',persone_views.every_persone,name='every_persone'),
    path('persone_edit/<int:id>',persone_views.persone_edit,name='persone_edit'),
    path('persone_edit_save',persone_views.persone_edit_save,name='persone_edit_save'),
    path('persone_delete',persone_views.persone_delete,name='persone_delete'),
    path('persone_search',persone_views.persone_search,name='persone_search'),


    path('person_wait',person_wait_views.person_wait,name='person_wait'),
    path('persone_reject',person_wait_views.persone_reject,name='persone_reject'),
    path('persone_count',person_wait_views.persone_count,name='persone_count'),
    path('persone_food/<int:id>',person_wait_views.persone_food,name='persone_food'),
    path('persone_food_save',person_wait_views.persone_food_save,name='persone_food_save'),

    path('persone_cloth/<int:id>',person_wait_views.persone_cloth,name='persone_cloth'),
    path('persone_cloth_save',person_wait_views.persone_cloth_save,name='persone_cloth_save'),

    path('persone_publicwork/<int:id>',person_wait_views.persone_publicwork,name='persone_publicwork'),
    path('persone_publicwork_save',person_wait_views.persone_publicwork_save,name='persone_publicwork_save'),

    path('persone_promotion/<int:id>',person_wait_views.persone_promotion,name='persone_promotion'),
    path('persone_promotion_save',person_wait_views.persone_promotion_save,name='persone_promotion_save'),



    path('province',views.province,name='province'),
    path('new_province',views.new_province,name='new_province'),
    path('province_list',views.province_list,name='province_list'),
    path('province_edit/<int:id>',views.province_edit,name='province_edit'),
    path('province_edit_save',views.province_edit_save,name='province_edit_save'),
    path('province_delete',views.province_delete,name='province_delete'),
    # the bellow path for districts 
    path('district',views.district,name='district'),
    path('new_district',views.new_district,name='new_district'),
    path('district_list',views.district_list,name='district_list'),
    path('district_edit/<int:id>',views.district_edit,name='district_edit'),
    path('district_edit_save',views.district_edit_save,name='district_edit_save'),
    path('district_delete',views.district_delete,name='district_delete'),

    path('material',persone_views.material,name='material')
    

    
]