from django.shortcuts import render
from django.urls import  reverse
from django.http import HttpResponseRedirect
from django.http.response import HttpResponse,JsonResponse
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse   
import json
from django.core.paginator import Paginator
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.core.files.storage import FileSystemStorage
from .models import *
from django.db.models import Q
from foodsection.models import *
from clothingsection.models import *
from promotion.models import *
from publicwork.models import *

@csrf_exempt 
def material(request):
    foodd = Food_name.objects.all()
    clothh = Clothing_name.objects.all()
    promotionn = Promotion_name.objects.all()
    publicc = Publicwork_name.objects.all()
    list = []
    part = request.POST.get('part')
    if part == "food":
        for i in foodd:
            list.append({'id':i.id,'name': i.name})
        return JsonResponse(list,safe=False)
    elif part == "cloth":
        for i in clothh:
            list.append({'id':i.id,'name': i.name})
        return JsonResponse(list,safe=False)
    elif part == "promotion":
        for i in promotionn:
            list.append({'id':i.id,'name': i.name})
        return JsonResponse(list,safe=False)
    elif part == "publicwork":
        for i in publicc:
            list.append({'id':i.id,'name': i.name})
        return JsonResponse(list,safe=False)
    else:
        return HttpResponse(False)
    print(list)
    

# this functions will show persiont informations page
def persone(request):
    district = District.objects.all()
    province = Province.objects.all()
    dist_list = []
    for i in district:
        dict = {'id': i.id,'district':i.district,'province_id':i.province.id}
        dist_list.append(dict)
    context = {
        'district':district,
        'province':province,
        'dist_list':dist_list,
        
    }
    return render(request,'hod/index.html',context)

#  this function will add a persone item
def persone_add(request):
    if request.method == "POST" and request.FILES['image']:
        
        main_province = request.POST.get('main_province')
        main_district = request.POST.get('main_district')
        main_vallige = request.POST.get('main_vallige')

        current_province = request.POST.get('current_province')
        current_district = request.POST.get('current_district')
        current_vallige = request.POST.get('current_vallige')

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        father = request.POST.get('father')
        grandfather = request.POST.get('grandfather')
        servitor = request.POST.get('servitor')
        date = request.POST.get('date')
        national_id = request.POST.get('national_id')
        phone = request.POST.get('phone')

        image = request.FILES['image']
        fss = FileSystemStorage()
        filename = fss.save(image.name, image)
        file_url = fss.url(filename)
        material = request.POST.getlist('material[]')

        part = request.POST.get('part')
        part_obj = 0
        
        for i in range(4):
            if part == 'food':
                part_obj = '1'
            elif part=='cloth':
                part_obj = '2'
            elif part == 'publicwork':
                part_obj = '3'
            else:
                part_obj = '4'
        
        try:
            main_pro_obj = Province.objects.get(id=main_province)
            main_dis_obj = District.objects.get(id=main_district)
            
            main = Main_Habitation(vallige=main_vallige,district=main_dis_obj,province=main_pro_obj)
            main.save()

            current_pro_obj = Province.objects.get(id=current_province)
            current_dis_obj = District.objects.get(id=current_district)
            current = Current_Habitation.objects.create(vallige=current_vallige,district=current_dis_obj,province=current_pro_obj)
            current.save()

            persone_obj = PersonInformation(image=file_url,code=part_obj,first_name=first_name,last_name=last_name,father_name=father,grandfather=grandfather,servitor=servitor,date=date,national_id=national_id,phone=phone,main_habitation=main,current_habitation=current)
            persone_obj.save()
            persone_last_id = PersonInformation.objects.latest('id')
            
            for i in material:
                # this code for foodsection
                if part == 'food':
                    material_obj = Food_name.objects.get(id=i)
                    pw = price_width(food=material_obj,persone=persone_last_id)
                    pw.save()

                # this code for clothing sections
                elif part=='cloth':
                    material_obj = Clothing_name.objects.get(id=i)
                    pn = price_number(cloth=material_obj,persone=persone_last_id)
                    pn.save()
                    
                
                # this code for publicwork section
                elif part == 'publicwork':
                    material_obj = Publicwork_name.objects.get(id=i)
                    ppn = publicwork_price_number(publicwork=material_obj,persone=persone_last_id)
                    ppn.save()
                    

                # this code for promotion section 
                else:
                    material_obj = Promotion_name.objects.get(id=i)
                    ppn = promotion_price_number(promotion=material_obj,persone=persone_last_id)
                    ppn.save()
                    
                    
            messages.success(request,'عملیات موافقانه انجام شد.')
            return HttpResponseRedirect(reverse('hod:persone'))
        except:
            messages.error(request,'پروسه ناکام شد.')
            return HttpResponseRedirect(reverse('hod:persone'))

#  this function will list persion infromation
def persone_list(request):
    main = Main_Habitation.objects.all()
    current = Current_Habitation.objects.all()
    persone = PersonInformation.objects.all()
    paginator = Paginator(persone,10)
    page_name = request.GET.get('page')
    page_obj = paginator.get_page(page_name)

    persone_list = []
    for i in persone:
        listt = {'id':i.id,'first_name':i.first_name, 'last_name':i.last_name,'image':i.image.url}
        persone_list.append(listt)


    context = {
        'main':main,
        'current':current,
        'persone':page_obj,
        'persone_list':persone_list,
    }
    return render(request,'hod/persone_list.html',context)

def every_persone(request,id):
    persone_obj = PersonInformation.objects.get(id=id)
    context = {
        'persone_obj':persone_obj
    }
    return render(request,'hod/every_persone.html',context)

# this function will show edit page
def persone_edit(request,id):
    district = District.objects.all()
    province = Province.objects.all()
    persone = PersonInformation.objects.get(id=id)
    dist_id = persone.main_habitation.district.id
    main = persone.main_habitation.province.id
    print('main : ',main)
    dist_list = []
    for i in district:
        dict = {'id': i.id,'district':i.district,'province_id':i.province.id}
        dist_list.append(dict)
    
    context = {
        'persone':persone,
        'province':province,
        'district':district,
        'dist_list':dist_list,
        'dist_id':dist_id,
    }
    
    return render(request,'hod/persone_edit.html',context)

def persone_edit_save(request):
    if request.method == "POST":
        
        main_province = request.POST.get('main_province')
        main_district = request.POST.get('main_district')
        main_vallige = request.POST.get('main_vallige')

        current_province = request.POST.get('current_province')
        current_district = request.POST.get('current_district')
        current_vallige = request.POST.get('current_vallige')

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        father = request.POST.get('father')
        grandfather = request.POST.get('grandfather')
        servitor = request.POST.get('servitor')
        date = request.POST.get('date')
        national_id = request.POST.get('national_id')
        phone = request.POST.get('phone')
        id = request.POST.get('id')
        material = request.POST.getlist('material[]')
        part = request.POST.get('part')

        #  the bellow code get Main Habitations and Current Habitations
        main_id = request.POST.get('main_id')
        current_id = request.POST.get('current_id')

        # the bellow code get and save image
        image = request.FILES['image']
        fss = FileSystemStorage()
        filename = fss.save(image.name, image)
        file_url = fss.url(filename)


        
        
        try:
            # the bellow code get Province and District instance for Main Habitations table
            main_pro_obj = Province.objects.get(id=main_province)
            main_dis_obj = District.objects.get(id=main_district)
            
            # get and save Main Habitations table
            main = Main_Habitation.objects.get(id=main_id)
            main.vallige = main_vallige
            main.province = main_pro_obj
            main.district = main_dis_obj
            main.save()
            # the bellow code get Province and District instance for Current Habitations table
            current_pro_obj = Province.objects.get(id=current_province)
            current_dis_obj = District.objects.get(id=current_district)
            # get and save Current Habitations table
            current = Current_Habitation.objects.get(id=current_id)
            current.province = current_pro_obj
            current.district = current_dis_obj
            current.vallige=current_vallige
            current.save()
            # save and get Person Informations Table
            persone_obj = PersonInformation.objects.get(id=id)
            persone_obj.status = '3'
            persone_obj.first_name=first_name
            persone_obj.last_name=last_name
            persone_obj.father_name=father
            persone_obj.grandfather=grandfather
            persone_obj.servitor=servitor
            persone_obj.date=date
            persone_obj.national_id=national_id
            persone_obj.phone=phone
            persone_obj.main_habitation=main
            persone_obj.current_habitation=current
            persone_obj.image = file_url
            
            match part:
                case "food":
                    persone_obj.code = '1'
                    price_width.objects.filter(persone=persone_obj).delete()
                    for i in material:
                        food_obj = Food_name.objects.get(id=i)
                        pw_obj = price_width(food=food_obj,persone=persone_obj)
                        pw_obj.save()
                case "cloth":
                    persone_obj.code = '2'
                    price_number.objects.filter(persone=persone_obj).delete()
                    for i in material:
                        cloth_obj = Clothing_name.objects.get(id=i)
                        pw_obj = price_number(cloth=cloth_obj,persone=persone_obj)
                        pw_obj.save()
                case "publicwork":
                    persone_obj.code = '3'
                    publicwork_price_number.objects.filter(persone=persone_obj).delete()
                    for i in material:
                        publicwork_obj = Publicwork_name.objects.get(id=i)
                        pw_obj = publicwork_price_number(publicwork=publicwork_obj,persone=persone_obj)
                        pw_obj.save()
                case "promotion":
                    persone_obj.code = '4'
                    promotion_price_number.objects.filter(persone=persone_obj).delete()
                    for i in material:
                        promotion_obj = Promotion_name.objects.get(id=i)
                        pw_obj = promotion_price_number(promotion=promotion_obj,persone=persone_obj)
                        pw_obj.save()
            persone_obj.save()

            
                
            
            messages.success(request,' ویرایش شد.')
            return HttpResponseRedirect(reverse('hod:persone_list'))
        except:
            messages.error(request,'ویرایش نشد.')
            return HttpResponseRedirect(reverse('hod:persone_list'))

# this function will delete an item of Persone Information Table
@csrf_exempt
def persone_delete(request):
    persone_id = request.POST.get('persone_id')
    try:
        PersonInformation.objects.get(id=persone_id).delete()
        return HttpResponse('حذف شد.')

    except:
        return HttpResponse('به مشکل برخورد.')

# this function will search item of Persone Information Table
@csrf_exempt
def persone_search(request):
    search = request.POST.get('search')
    
    search_obj = PersonInformation.objects.filter(Q(first_name__contains=search) | Q(last_name__contains=search) |
     Q(father_name__contains=search) | Q(phone__contains=search) | Q(id__contains=search) | Q(date__contains=search))
    if search_obj != "":
        search_list = []
        for i in search_obj:
            small_search = {'id':i.id,'first_name':i.first_name,'last_name':i.last_name,'phone':i.phone,'father_name':i.father_name,
            'date':str(i.date),'code':i.code,'image':i.image.url}
            search_list.append(small_search)
        return JsonResponse(json.dumps(search_list),safe=False)
    else:
        return HttpResponse('به مشکل برخورد.')

