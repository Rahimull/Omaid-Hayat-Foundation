from django.shortcuts import render
from django.urls import  reverse
from django.http import HttpResponseRedirect
from django.http.response import HttpResponse,JsonResponse
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse   
import json
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.core.files.storage import FileSystemStorage
from .models import PersonInformation,Province,District,Main_Habitation,Current_Habitation
from foodsection.models import *
from clothingsection.models import *
from promotion.models import *
from publicwork.models import *


def person_wait(request):
    person = PersonInformation.objects.filter(status=3);
    context = {
        'person_wait': person
    }
    return render(request,'hod/person_waiting.html',context)

@csrf_exempt        
def persone_reject(request):
    persone_id = request.POST.get('persone_id')

    try:
        person_obj = PersonInformation.objects.get(id=persone_id);
        person_obj.status = 2;
        person_obj.save()

        return HttpResponse('انجام شد.')
    except:
        return HttpResponse('پروسه ناکام شد.')
@csrf_exempt
def persone_count(request):
    person_count = request.POST.get('test')
    person_obj = PersonInformation.objects.filter(status=3).count();
    try:
        return HttpResponse(person_obj)
    except:
        return HttpResponse('Null')


# ثبت کردن اشخاص که بخش خوراکی را انتخاب کردن
def persone_food(request,id):
    persone_obj = PersonInformation.objects.get(id=id)
    price = price_width.objects.all()
   
    
    context = {
        'persone_obj':persone_obj,
        'price_width':price,
    }
    return render(request,'hod/persone_food.html',context)

def persone_food_save(request):
    if request.method == 'POST':
        persone_id = request.POST.get('persone_id')
        food = request.POST.getlist('food[]')
        price = request.POST.getlist('price[]')
        width = request.POST.getlist('width[]')
        try:
            persone_obj = PersonInformation.objects.get(id=persone_id)
            persone_obj.status = '1'
            persone_obj.save()
            for i in range(len(food)):
                pw_obj = price_width.objects.get(id=food[i])
                pw_obj.price = price[i]
                pw_obj.width = width[i]
                pw_obj.save()
            messages.success(request,'عملیات موافقانه انجام شد.')
            return HttpResponseRedirect(reverse('hod:person_wait'))
        except:
            messages.error(request,'پروسه ناکام شد.')
            return HttpResponseRedirect(reverse('hod:person_wait'))
    return HttpResponse("با روش مناسب ارسال کنید!!!!!!")


# ثبت کردن اشخاص که بخش پوشاکی را انتخاب کردن
def persone_cloth(request,id):
    persone_obj = PersonInformation.objects.get(id=id)
    pn = price_number.objects.all()
    
    context = {
        'persone_obj':persone_obj,
        'price_number':pn,
    }
    return render(request,'hod/persone_cloth.html',context)

def persone_cloth_save(request):
    if request.method == 'POST':
        persone_id = request.POST.get('persone_id')
        cloth = request.POST.getlist('cloth[]')
        price = request.POST.getlist('price[]')
        number = request.POST.getlist('number[]')
        try:
            persone_obj = PersonInformation.objects.get(id=persone_id)
            persone_obj.status = '1'
            persone_obj.save()
            for i in range(len(cloth)):
                pn_obj = price_number.objects.get(id=cloth[i])
                pn_obj.price = price[i]
                pn_obj.number = number[i]
                pn_obj.save()
            messages.success(request,'عملیات موافقانه انجام شد.')
            return HttpResponseRedirect(reverse('hod:person_wait'))
        except:
            messages.error(request,'پروسه ناکام شد.')
            return HttpResponseRedirect(reverse('hod:person_wait'))
    return HttpResponse("با روش مناسب ارسال کنید!!!!!!")
    
# ثبت کردن اشخاص که بخش تاسیسات را انتخاب کردن
def persone_publicwork(request,id):
    persone_obj = PersonInformation.objects.get(id=id)
    context = {
        'persone_obj':persone_obj,
        
    }
    return render(request,'hod/persone_publicwork.html',context)

def persone_publicwork_save(request):
    if request.method == 'POST':
        persone_id = request.POST.get('persone_id')
        publicwork = request.POST.getlist('publicwork[]')
        price = request.POST.getlist('price[]')
        number = request.POST.getlist('number[]')
        try:
            persone_obj = PersonInformation.objects.get(id=persone_id)
            persone_obj.status = '1'
            persone_obj.save()
            for i in range(len(publicwork)):
                ppn = publicwork_price_number.objects.get(id=publicwork[i])
                ppn.price = price[i]
                ppn.number = number[i]
                ppn.save()
            messages.success(request,'عملیات موافقانه انجام شد.')
            return HttpResponseRedirect(reverse('hod:person_wait'))
        except:
            messages.error(request,'پروسه ناکام شد.')
            return HttpResponseRedirect(reverse('hod:person_wait'))
    return HttpResponse("با روش مناسب ارسال کنید!!!!!!")
    
# ثبت کردن اشخاص که بخش ارتقاء ظرفیت را انتخاب کردن
def persone_promotion(request,id):
    persone_obj = PersonInformation.objects.get(id=id)
    ppn = promotion_price_number.objects.all()
    context = {
        'persone_obj':persone_obj,
        'ppn':ppn,
    }
    return render(request,'hod/persone_promotion.html',context)

def persone_promotion_save(request):
    if request.method == 'POST':
        persone_id = request.POST.get('persone_id')
        promotion = request.POST.getlist('promotion[]')
        price = request.POST.getlist('price[]')
        number = request.POST.getlist('number[]')
        try:
            persone_obj = PersonInformation.objects.get(id=persone_id)
            persone_obj.status = '1'
            persone_obj.save()
            for i in range(len(promotion)):
                promotion_obj = promotion_price_number.objects.get(id=promotion[i])
                promotion_obj.price = price[i]
                promotion_obj.number = number[i]
                promotion_obj.save()
            messages.success(request,'عملیات موافقانه انجام شد.')
            return HttpResponseRedirect(reverse('hod:person_wait'))
        except:
            messages.error(request,'پروسه ناکام شد.')
            return HttpResponseRedirect(reverse('hod:person_wait'))
    return HttpResponse("با روش مناسب ارسال کنید!!!!!!")
    

