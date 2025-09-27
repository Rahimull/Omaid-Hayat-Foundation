from django.db import models
from hod.models import PersonInformation
from django.utils.translation import gettext as dari

# Create your models here.
# جدول مواد خوراکی

class Food_name(models.Model):
    name = models.CharField(dari("اسم مواد"),max_length=100)
    def __str__(self):
        return self.name


class price_width(models.Model):
    price = models.IntegerField(dari("قیمت جنس "),default=10)
    width = models.IntegerField(dari(" وزن جنس"),default=5)
    food = models.ForeignKey('Food_name', verbose_name=dari('نام مواد'),related_name='price_width', on_delete=models.DO_NOTHING,blank=True,null=True) 
    persone = models.ForeignKey(PersonInformation,related_name='price_width',verbose_name=dari('اشخاص مستحق'),on_delete=models.CASCADE,blank=True,null=True)


   