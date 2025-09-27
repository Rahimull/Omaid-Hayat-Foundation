from django.http.response import HttpResponse
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse 
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt 
from . models import *
from hod.models import *


# Create your views here.
def promotion(request):
    persone = PersonInformation.objects.all()
    context = {
        'persone':persone,
    }
    return render(request,'promotion/new_promotion.html',context)
# add promotion in the database
def new_promotion(request):
    if request.method == "POST":
        name = request.POST.get('name')
        try:
            new_promotion = Promotion_name(name=name)
            new_promotion.save()
            messages.success(request, 'موافقانه ذخیره شد.')
            return HttpResponseRedirect(reverse("promotion:promotion"))
        except:
            messages.error(request, 'پروسه ناکام شد معلومات ذخیره نشد.')
            return HttpResponseRedirect(reverse("promotion:promotion"))
    return render(request,'promotion/new_promotion.html')

          
    return render(request,'promotion/new_promotion.html',context)
def promotion_list(request):
    list = Promotion_name.objects.all()
    context = {
        'promotion_list':list,
    }
    return render(request,'promotion/promotion_list.html',context)

# promotion edit


def promotion_edit(request,id):
    promotion_id = Promotion_name.objects.get(id=id)
    context = {
        'promotion':promotion_id,
    }
    return render(request,'promotion/promotion_edit.html',context)

def promotion_edit_save(request):
    id = request.POST.get('id')
    name = request.POST.get('name')

    try:
        new_promotion = Promotion_name.objects.get(id=id)
        new_promotion.name = name
        new_promotion.save()

        messages.success(request, 'موافقانه ذخیره شد.')
        return HttpResponseRedirect(reverse("promotion:promotion_list"))
    except:
        messages.error(request, 'پروسه ناکام شد معلومات ذخیره نشد.')
        return HttpResponseRedirect(reverse("promotion:promotion_list"))

# promotion delate
@csrf_exempt 
def promotion_delate(request):
    promotion_id = request.POST.get("promotion_id")
    try:
        promotion = Promotion_name.objects.get(id=promotion_id).delete()
        return HttpResponse("با موافقانه حذف شد.")
    except:
        return HttpResponse("متاءسفانه حذف نشد.")