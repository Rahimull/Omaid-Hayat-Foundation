from django.http.response import HttpResponse
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse 
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt 
from . models import *
from hod.models import *


# Create your views here.
def publicwork(request):
    return render(request,'publicwork/new_publicwork.html')
# add publicwork in the database

def new_publicwork(request):
    if request.method == "POST":
        name = request.POST.get('name')

        try:
            new_publicwork = Publicwork_name(name=name)
            new_publicwork.save()
            messages.success(request, 'موافقانه ذخیره شد.')
            return HttpResponseRedirect(reverse("publicwork:publicwork"))
        except:
            messages.error(request, 'پروسه ناکام شد معلومات ذخیره نشد.')
            return HttpResponseRedirect(reverse("publicwork:publicwork"))
    return render(request,'publicwork/new_publicwork.html')

          
    return render(request,'publicwork/new_publicwork.html',context)
def publicwork_list(request):
    list = Publicwork_name.objects.all()
    context = {
        'publicwork_list':list,
    }
    return render(request,'publicwork/publicwork_list.html',context)

# publicwork edit


def publicwork_edit(request,id):
    publicwork_id = Publicwork_name.objects.get(id=id)
    
    context = {
        'publicwork':publicwork_id,
    }
    return render(request,'publicwork/publicwork_edit.html',context)

def publicwork_edit_save(request):
    id = request.POST.get('id')
    name = request.POST.get('name')
   
    try:
        new_publicwork = Publicwork_name.objects.get(id=id)
        new_publicwork.name = name
        new_publicwork.save()
        messages.success(request, 'موافقانه ذخیره شد.')
        return HttpResponseRedirect(reverse("publicwork:publicwork_list"))
    except:
        messages.error(request, 'پروسه ناکام شد معلومات ذخیره نشد.')
        return HttpResponseRedirect(reverse("publicwork:publicwork_list"))

# publicwork delate
@csrf_exempt 
def publicwork_delate(request):
    publicwork_id = request.POST.get("publicwork_id")
    try:
        publicwork = Publicwork_name.objects.get(id=publicwork_id).delete()
        return HttpResponse("با موافقانه حذف شد.")
    except:
        return HttpResponse("متاءسفانه حذف نشد.")
