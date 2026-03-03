from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from irondecine.contactusforms import*
from .models import *
from django.db.models import Q
from django.core.paginator import Paginator
from irondata.models import *
import csv
from openpyxl import Workbook
from ironuser.models import *

# Create your views here.
# @login_required(login_url='/adminlogin/')
def admindashbord(request):
    if not request.user.is_staff:
        return redirect('/adminlogin/')

    return render(request,'admindashbord/dashbord.html')

def adminregister(request):
    
    if request.method == 'POST':
        uname = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'admindashbord/adminregister.html')

        if User.objects.filter(username=uname).exists():
            messages.info(request, 'Username already taken.')
            return render(request, 'admindashbord/adminregister.html')

        user = User.objects.create_user(username=uname, email=email, password=password1)
        user.is_staff = True
        user.save()
        messages.success(request, 'User created successfully.')
        return render(request,'admindashbord/adminlogin.html')

    return render(request, 'admindashbord/adminregister.html')

# def adminlogin(request):
#     if request.method == 'POST':
#         uname = request.POST.get('username')
#         password1 = request.POST.get('password1')
#         if not User.objects.filter(username=uname).exists():
#             messages.info(request,'username is unvalid')
#             return render(request,'admindashbord/adminlogin.html')
#         else:
#             u = authenticate(username=uname,password=password1)
#             if u is not None:
#                 login(request,u)
#                 return render(request,'admindashbord/dashbord.html')
#             else:
#                 messages.info(request,'unvalid password')
#                 return render(request,'admindashbord/adminlogin.html')
        
    
#     return render(request,'admindashbord/adminlogin.html')




def adminlogin(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        password = request.POST.get('password1')

        user = authenticate(request, username=uname, password=password)

        if user is not None:
            if user.is_staff:
                login(request, user)
                return redirect('/admindashbord/')  # Admin dashboard
            else:
                messages.error(request, 'wrong password.')
        else:
            messages.error(request, 'Invalid username or password.')
        # if user is not None and user.is_staff:
        #     login(request, user)
        #     return redirect('admindashbord')  # login success → go to dashboard
        # else:
        #     messages.error(request, 'Invalid username or password.')
        #     return render(request, 'admindashbord/adminlogin.html')

    return render(request, 'admindashbord/adminlogin.html')



def adminlogout(request):
    logout(request)
    return redirect('adminlogin')



def countactusdatashow(request):
    query = request.GET.get('search')
    if query:
        coundata=Countactus.objects.filter( Q(name__icontains=query) |
            Q(phoneno__icontains=query) |
            Q(email__icontains=query) |
            Q(massage__icontains=query))
    else:
        coundata = Countactus.objects.all()
    countactusdatass={
        'countactusdatas':coundata,
        'search_term': query
    }
     
    return  render(request,'admindashbord/countactusdata.html',countactusdatass)


def adminservice(request):
    data = Service.objects.all()
    paginator = Paginator(data,2)  # 5 services per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admindashbord/adminservice.html', {'jeel':page_obj })


def userregisterdata(request):
    r1 = User.objects.all()
    paginator = Paginator(r1, 2)  # 5 users per page
    page_number = request.GET.get('page')
    jeel= paginator.get_page(page_number)
    print(jeel)
    print(paginator)
    print(page_number)
    
    context={
        'jeell':jeel
    }
    return render(request,'admindashbord/userregisterdata.html',context)

def registercsv(request):
    response =HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="Register_User.csv"'
    writer= csv.writer(response)
    writer.writerow(['ID','USERNAME','EMAIL','PASSWORD'])
    for r in User.objects.all():
        writer.writerow([r.id,r.username,r.email,r.password])
    return response

def registerexcel(request):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = 'Register_User_Excel'

    sheet.append(['ID','USERNAME','EMAIL','PASSWORD'])
  
    for r in User.objects.all():
        
        sheet.append([r.id,r.username,r.email,r.password])
    # sheet.append([r.id,r.name,r.des,r.images.path])
  
    response =HttpResponse(content_type='application/vnd.openexmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=Students_with_photos.xlsx'
    workbook.save(response)
    return response




def admingallery(request):
    data = Gallery.objects.all()
    paginator = Paginator(data,2)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admindashbord/admingallery.html',{'jeel':page_obj })



def adminartis(request):
    data = Home.objects.all()
    paginator = Paginator(data,2)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admindashbord/adminartis.html',{'jeelhome':page_obj })




def adminhomeevent(request):
    data = Eventadd.objects.all()
    paginator = Paginator(data,2)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admindashbord/adminhomeevent.html',{'jeelhome':page_obj })



def admineventimage(request):
    data = Eventimage.objects.all()
    paginator = Paginator(data,2)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admindashbord/admineventimage.html',{'jeeleventimage':page_obj })





def adminevent(request):
    data = Event.objects.all()
    paginator = Paginator(data,2)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admindashbord/adminevent.html',{'jeelevent':page_obj })



def adminbooking(request):
    data = Booking.objects.all()
    paginator = Paginator(data,2)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admindashbord/adminbooking.html',{'jeelbooking':page_obj })

