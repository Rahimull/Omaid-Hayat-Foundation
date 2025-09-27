from django.contrib import admin
from . models import PersonInformation,Province,District,Main_Habitation,Current_Habitation,BackgroundImage
# Register your models here.
admin.site.register(PersonInformation)
admin.site.register(District)
admin.site.register(Province)
admin.site.register(Main_Habitation)
admin.site.register(Current_Habitation)
admin.site.register(BackgroundImage)

