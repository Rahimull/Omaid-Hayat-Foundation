from django.http.response import HttpResponse
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse 
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt

from hod.models import PersonInformation 
from . models import Food_name, price_width


# Create your views here.
def food(request):
    return render(request,'foodsection/new_food.html')


# add food in the database

def new_food(request):
    if request.method == "POST":
        name = request.POST.get('name')
        try:
            food_obj = Food_name(name=name)
            food_obj.save()
            messages.success(request, 'موافقانه ذخیره شد.')
            return HttpResponseRedirect(reverse("foodsection:food"))
        except:
            messages.error(request, 'پروسه ناکام شد معلومات ذخیره نشد.')
            return HttpResponseRedirect(reverse("foodsection:food"))
    return render(request,'foodsection/new_food.html')

          
    
def food_list(request):
    list = Food_name.objects.all()
    persone_obj = PersonInformation.objects.all()
    context = {
        'food_list_obj':list,
        'persone_obj':persone_obj

    }
    return render(request,'foodsection/food_list.html',context)



# food edit


def food_edit(request,id):
    food_id = Food_name.objects.get(id=id)
    context = {
        'food':food_id,
    }
    return render(request,'foodsection/food_edit.html',context)

def food_edit_save(request):
    id = request.POST.get('id')
    name = request.POST.get('name')
    
    try:
        new_food = Food_name.objects.get(id=id)
        new_food.name = name
        new_food.save()

        messages.success(request, 'موافقانه ذخیره شد.')
        return HttpResponseRedirect(reverse("foodsection:food_list"))
    except:
        messages.error(request, 'پروسه ناکام شد معلومات ذخیره نشد.')
        return HttpResponseRedirect(reverse("foodsection:food_list"))

# food delate
@csrf_exempt 
def food_delate(request):
    food_id = request.POST.get("food_id")
    try:
        food = Food_name.objects.get(id=food_id).delete()
        return HttpResponse("با موافقانه حذف شد.")
    except:
        return HttpResponse("متاءسفانه حذف نشد.")

