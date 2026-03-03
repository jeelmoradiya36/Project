from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from ironuser.forms import*
from irondata.models import Event  
# Create your views here.
# def userregister(request):
#     if request.method=='POST':
#         uname=request.POST.get('username')
#         email=request.POST.get('email')
#         password1=request.POST.get('password1')
#         password2=request.POST.get('password2')
#         if User/object.filter(username=uname).exists():
#             messages.info(request,'user already taken')
#             return render(request,'ironuser/userregister.html')
#         u=User.objects.create(username=uname,email=email)
#         u.set_password(password1)
#         u.save()
#         return HttpResponsett('user created')
        
#     return render(request,'ironuser/userregister.html')

def userregister(request):
   

    if request.method == 'POST':
        uname = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'ironuser/userregister.html')

        if User.objects.filter(username=uname).exists():
            messages.info(request, 'Username already taken.')
            return render(request, 'ironuser/userregister.html')

        user = User.objects.create_user(username=uname, email=email, password=password1)
        user.save()
        messages.success(request, 'User created successfully.')
        return render(request,'ironuser/userlogin.html')
    return render(request, 'ironuser/userregister.html')
def userlogin(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        password1 = request.POST.get('password1')
        if not User.objects.filter(username=uname).exists():
            messages.info(request,'username is unvalid')
            return render(request,'ironuser/userlogin.html')
        else:
            u = authenticate(username=uname,password=password1)
            if u is not None:
                login(request,u)
                return redirect('home')
                # return render(request,'irondecine/home.html')
            else:
                messages.info(request,'unvalied password')
                return render(request,'ironuser/userlogin.html')
        
    
    return render(request,'ironuser/userlogin.html')


# def userregisterdata(request):
#     r1 = User.objects.all()
#     paginator = Paginator(r1, 2)  # 5 users per page
#     page_number = request.GET.get('page')
#     jeel= paginator.get_page(page_number)
#     print(jeel)
#     print(paginator)
#     print(page_number)
    
#     context={
#         'jeell':jeel
#     }
#     return render(request,'ironuser/userregisterdata.html',context)






# def updateuserregister(request,id):
#     up=User.objects.get(id=id)
#     print(up)
#     if request.method == 'POST':
#         uname=request.POST.get('username')
#         uemail=request.POST.get('email')
#         upassword=request.POST.get('password1')
#         up.username=uname
#         up.email=uemail
#         up.password1=upassword

#         up.save()
#         return redirect('/userregisterdata/')
    
#     updatedata={
#         'updateddata':up
#     }
#     return render(request, 'ironuser/updateuserregister.html.html',updatedata)
@login_required(login_url='/adminlogin/')
def updateuserregister(request, id):
    user = User.objects.get(id=id)

    if request.method == 'POST':
        uname = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password1')

        user.username = uname
        user.email = email

        if password:
            user.set_password(password)  # Important: Never store raw passwords
        user.save()

        messages.success(request, 'User updated successfully!')
        return redirect('/userregisterdata/')  # Redirect to user data list

    return render(request, 'ironuser/updateuserregister.html', {'updateddata': user})


def userlogout(request):
    logout(request)
    return redirect('home')




@login_required(login_url='/userlogin/')
def book_event(request, id):
    event = Event.objects.get(id=id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.event = event
            booking.user = request.user
            booking.save()
           
            messages.success(request, "🎉 ✅ Booking successful! See you at the event.")
            return redirect('event')  # or any other page
    else:
        form = BookingForm()
    return render(request, 'ironuser/bookevent.html', {'form': form, 'event': event})
