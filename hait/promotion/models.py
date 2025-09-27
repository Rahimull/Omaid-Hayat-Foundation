from django.db import models
from hod.models import PersonInformation
from django.utils.translation import gettext as dari

class Promotion_name(models.Model):
    name = models.CharField(dari("اسم مواد"),max_length=100)
    def __str__(self):
        return self.name


class promotion_price_number(models.Model):
    price = models.IntegerField(dari("قیمت جنس "),default=0)
    number = models.IntegerField(dari(" تعداد جنس "),default=0)
    promotion = models.ForeignKey('Promotion_name', verbose_name=dari('نام مواد'),related_name='price_number', on_delete=models.DO_NOTHING) 
    persone = models.ForeignKey(PersonInformation,related_name='promotion_price_number',verbose_name=dari('اشخاص مستحق'),on_delete=models.CASCADE,blank=True,null=True)





    
