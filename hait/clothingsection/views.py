from django.http.response import HttpResponse
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse 
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt 
from . models import *
from hod.models import *


# Create your views here.
def clothing(request):
    persone = PersonInformation.objects.all()
    clothing = Clothing_name.objects.all()
    pn = price_number.objects.all()
    context = {
        'persone':persone,
        'clothing':clothing,
        'pn':pn,
    }
    return render(request,'clothingsection/new_clothing.html',context)
# add clothing in the database
def new_clothing(request):
    if request.method == "POST":
        name = request.POST.get('name')
        try:
            new_clothing = Clothing_name(name=name)
            new_clothing.save()
            messages.success(request, 'موافقانه ذخیره شد.')
            return HttpResponseRedirect(reverse("clothingsection:clothing"))
        except:
            messages.error(request, 'پروسه ناکام شد معلومات ذخیره نشد.')
            return HttpResponseRedirect(reverse("clothingsection:clothing"))
    return render(request,'clothingsection/new_clothing.html')

          
    return render(request,'clothingsection/new_clothing.html',context)
def clothing_list(request):
    list = Clothing_name.objects.all()
    context = {
        'clothing_list':list,
    }
    return render(request,'clothingsection/clothing_list.html',context)

# clothing edit


def clothing_edit(request,id):
    clothing_id = Clothing_name.objects.get(id=id)
    context = {
        'clothing':clothing_id,
    }
    return render(request,'clothingsection/clothing_edit.html',context)

def clothing_edit_save(request):
    id = request.POST.get('id')
    name = request.POST.get('name')

    try:
        new_clothing = Clothing_name.objects.get(id=id)
        new_clothing.name = name
        new_clothing.save()
        messages.success(request, 'موافقانه ذخیره شد.')
        return HttpResponseRedirect(reverse("clothingsection:clothing_list"))
    except:
        messages.error(request, 'پروسه ناکام شد معلومات ذخیره نشد.')
        return HttpResponseRedirect(reverse("clothingsection:clothing_list"))

# clothing delate
@csrf_exempt 
def clothing_delate(request):
    clothing_id = request.POST.get("clothing_id")
    try:
        clothing = Clothing_name.objects.get(id=clothing_id).delete()
        return HttpResponse("با موافقانه حذف شد.")
    except:
        return HttpResponse("متاءسفانه حذف نشد.")


