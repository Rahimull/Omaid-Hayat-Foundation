from django.db import models
from django.utils.translation import gettext as dari

# Create your models here.
class BackgroundImage(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()
    iamge = models.ImageField( upload_to='background_image/')
    date = models.DateField(auto_now=False, auto_now_add=True)

class Main_Habitation(models.Model):
    vallige = models.CharField(dari('قریه'),max_length=100)
    district = models.ForeignKey('District',verbose_name=dari('ولسوالی '),related_name="main",on_delete=models.DO_NOTHING,blank=True,null=True)
    province = models.ForeignKey('Province',verbose_name=dari('ولایت '),related_name="main",on_delete=models.DO_NOTHING,blank=True,null=True)

class Current_Habitation(models.Model):
    vallige = models.CharField(dari('قریه'),max_length=100)
    district = models.ForeignKey('District',verbose_name=dari('ولسوالی '),related_name="current",on_delete=models.DO_NOTHING,blank=True,null=True)
    province = models.ForeignKey('Province',verbose_name=dari('ولایت '),related_name="current",on_delete=models.DO_NOTHING,blank=True,null=True)

    def __str__(self):
        return self.vallige
    

class District(models.Model):
    district = models.CharField(dari('ولسوالی یا ناحیه'),max_length=50)
    province = models.ForeignKey('Province',verbose_name=dari('ولایت '),related_name="District",on_delete=models.DO_NOTHING,blank=True,null=True)

    def __str__(self):
        return self.district
    
class Province(models.Model):
    province = models.CharField(dari('ولایت'),max_length=50)
    def __str__(self):
        return self.province


        
part = (
    ('1','food'),
    ('2','cloth'),
    ('3','publicwork'),
    ('4','promotion'),
)    

class PersonInformation(models.Model):
    first_name = models.CharField(dari('اسم'),max_length=100)
    last_name = models.CharField(dari('تخلص'),max_length=100)
    father_name = models.CharField(dari('سم پدر'),max_length=100)
    grandfather = models.CharField(dari('اسم پدرکلان'),max_length=100)
    phone = models.CharField(dari('شماره تلفون'),max_length=15)
    national_id = models.IntegerField(dari('تذکره'))
    servitor = models.CharField(dari('اسم سروی کننده'),max_length=100)
    main_habitation = models.ForeignKey('Main_Habitation',verbose_name=dari('سکونت اصلی'),on_delete=models.CASCADE,blank=True,null=True)
    current_habitation = models.ForeignKey('Current_Habitation',verbose_name=dari('سکونت فعلی'),on_delete=models.CASCADE,blank=True,null=True)
    date = models.DateField(dari('تاری ثبت'),auto_now=False,auto_now_add=True)
    status = models.IntegerField(default=3)
    image = models.ImageField(upload_to='media/')
    code = models.CharField(dari("کد"), max_length=10,default='1',choices=part)

    def __str__(self):
        return self.first_name


    
        

        

