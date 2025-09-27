from django.shortcuts import render
from django.urls import  reverse
from django.http import HttpResponseRedirect
from django.http.response import HttpResponse
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from .models import PersonInformation,Province,District,BackgroundImage
from django.core.files.storage import FileSystemStorage

# Create your views here.
# this will show province page


def home(request):
    persone_list = PersonInformation.objects.filter(status=3).count();
    lastt = BackgroundImage.objects.latest('id')
    
    background = BackgroundImage.objects.all().order_by('-id')[:3]

    
    context = {
        'persone_list':persone_list,
        'background':background,
    }
    return render(request,'base.html',context)

def background(request):
    return render(request,'hod/backgroundimage.html')
def background_save(request):
    if request.method == 'POST' and request.FILES['image']:
        aria_name = request.POST.get('aria_name')
        description = request.POST.get('description')
        bimage = request.FILES['image']

        fss = FileSystemStorage()
        image_name = fss.save(bimage.name,bimage)
        image_url = fss.url(image_name)
        try:
            background_obj = BackgroundImage(name=aria_name,description=description,iamge=image_url)
            background_obj.save()
            messages.success(request,'ذخیره شد.')
            return HttpResponseRedirect(reverse('hod:background'))
        except:
            messages.error(request,' ذخیره نشد.')
            return HttpResponseRedirect(reverse('hod:background'))


    return HttpResponse("با روش درست ارسال نکردین.")

def background_list(request):
    background_obj = BackgroundImage.objects.all()
    context = {
        'background':background_obj
    }
    return render(request,'hod/background_list.html',context)

def province(request):
    return render(request,'hod/provence.html')

# this function will save new province
def new_province(request):
    if request.method !="POST":
        return HttpResponse("معلومات به شکل درست ارسال نشده.")
    else:
        province = request.POST.get('province')
        try:
            obj = Province(province=province)
            obj.save()
            messages.success(request,'ولایت جدید ذخیره شد')
            return HttpResponseRedirect(reverse('hod:province'))
        except:
            messages.error(request,'ولایت جدید ذخیره نشد.')
            return HttpResponseRedirect(reverse('hod:province'))


# this function list or manage province
def province_list(request):
    province = Province.objects.all()
    context = {'province':province}
    return render(request,'hod/province_list.html',context)

# this function show province edit page
def province_edit(request,id):
    province = Province.objects.get(id=id)
    context ={'province':province}
    return render(request,'hod/province_edit.html',context)

# this function update provinct
def province_edit_save(request):
    if request.method !="POST":
        return HttpResponse('معلومات به شکل درست ارسال نشد.')
    else:
        new_pro = request.POST.get('province')
        new_id = request.POST.get('id')
        try:
            pro_obj = Province.objects.get(id=new_id)
            pro_obj.province = new_pro
            pro_obj.save()
            messages.success(request,'با شکل درست ویرایش شد.')
            return HttpResponseRedirect(reverse('hod:province_list'))
        except:
            messages.error(request,'ویرایش نشد.')
            return HttpResponseRedirect(reverse('hod:province_list'))


# this function will delete province item
@csrf_exempt
def province_delete(request):
    province_id = request.POST.get('province_id')
    try:
        Province.objects.get(id=province_id).delete()
        return HttpResponse("موافقانه حذف شد.")
    except:
        return HttpResponse("متاءسفانا حذف نشد.")


# this function will show district page
def district(request):
    province = Province.objects.all()
    context = {'province':province}
    return render(request,'hod/district.html',context)

# this function will save new district
def new_district(request):
    if request.method !="POST":
        return HttpResponse("معلومات به شکل درست ارسال نشده.")
    else:
        province = request.POST.get('province')
        district = request.POST.get('district')
        pro = Province.objects.get(id=province)
        print(pro,district)
        try:
            distr = District(district=district,province=pro)
            distr.save()
            messages.success(request,'ولسوالی جدید ذخیره شد')
            return HttpResponseRedirect(reverse('hod:district'))
        except:
            messages.error(request,'ولسوالی جدید ذخیره نشد.')
            return HttpResponseRedirect(reverse('hod:district'))


# this function list or manage district
def district_list(request):
    district = District.objects.all()
    context = {'district':district}
    return render(request,'hod/district_list.html',context)

# this function show district edit page
def district_edit(request,id):
    district = District.objects.get(id=id)
    province = Province.objects.all()
    context ={
        'district':district,
        'province':province,
        }
    return render(request,'hod/district_edit.html',context)

# this function update district
def district_edit_save(request):
    if request.method !="POST":
        return HttpResponse('معلومات به شکل درست ارسال نشد.')
    else:
        new_pro = request.POST.get('province')
        new_dist = request.POST.get('district')
        new_id = request.POST.get('id')
        print(new_pro,new_dist,new_id)
        dis_obj = District.objects.get(id=new_id)
        pro_obj = Province.objects.get(id=new_pro)
        try:
            dis_obj.province = pro_obj
            dis_obj.district = new_dist
            dis_obj.save()

            messages.success(request,'با شکل درست ویرایش شد.')
            return HttpResponseRedirect(reverse('hod:district_list'))
        except:
            messages.error(request,'ویرایش نشد.')
            return HttpResponseRedirect(reverse('hod:district_list'))


# this function will delete province item
@csrf_exempt
def district_delete(request):
    district_id = request.POST.get('district_id')
    try:
        District.objects.get(id=district_id).delete()
        return HttpResponse("موافقانه حذف شد.")
    except:
        return HttpResponse("متاءسفانا حذف نشد.")





