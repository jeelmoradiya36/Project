from django.shortcuts import render
from django.shortcuts import redirect
from irondecine.contactusforms import*
from django.http import HttpResponse
from .models import *
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from irondata.models import *
from ironuser.models import *
import csv
from openpyxl import Workbook
def indexpage(request):
    jeel = Home.objects.all()
    jeelll=Eventadd.objects.all()
    jeeleventimage=Eventimage.objects.all()
    cont={
        'jeels':jeel,
        'event':jeelll,
        'eventimage':jeeleventimage
    }
    return render(request, 'irondecine/home.html',cont)

def aboutpage(request):
    return render(request, 'irondecine/about.html')

def gallerypage(request):
    jeel = Gallery.objects.all()
    jeeleventimage=Eventimage.objects.all()
    cont={
        'jeel':jeel,
        'eventimage':jeeleventimage
    }
    return render(request, 'irondecine/gallery.html',cont)

def servicepage(request):
    jeel = Service.objects.all()
    cont={
        'jeel':jeel
    }
    return render(request, 'irondecine/service.html',cont)





def eventpage(request):
    # jeelevent=Eventadd.objects.all()
    # events=Event.objects.all()
    # cont={
    #     'events':events,
    #     'event':jeelevent
    # }
    selected_category = request.GET.get('category')
    selected_date = request.GET.get('date')  # For date filtering

    events = Event.objects.all()

    if selected_category:
        events = events.filter(category=selected_category)
    if selected_date:
        events = events.filter(date=selected_date)

    paginator = Paginator(events,2)  # Show 6 events per page
    page = request.GET.get('page')
    paged_events = paginator.get_page(page)

    jeelevent = Eventadd.objects.all()

    context = {
        'events': paged_events,
        'event': jeelevent,
        'selected_category': selected_category,
        'selected_date': selected_date,
    }
    
    return render(request, 'irondecine/event.html',context)

def errorpage(request):
    
    return render(request, 'irondecine/error.html')






def contactuspage(request):
    jeell=Countactus.objects.all()
    if request.method == 'POST':
        data=request.POST
        print(data)
        contactname=request.POST.get('name')
        contactphoneno=request.POST.get('phoneno')
        contactemail=request.POST.get('email')
        contactmessage=request.POST.get('massage')
        print(contactname,contactphoneno,contactemail,contactmessage )
        contactalldata=Countactus.objects.create(name=contactname,phoneno=contactphoneno,email=contactemail,massage=contactmessage)
        print(contactalldata)
        return HttpResponse("""
            <script>
                alert("Massage send successful!");
                window.location.href = "/contactus/";
            </script>
        """)
    
    # jeell=Countactus.objects.all()
    
    if request.GET.get('search'):
        store=request.GET.get('search')
        print(store)
        q=Q(Q(name__icontains=store)|Q(massage__icontains=store))
        jeell=Countactus.objects.filter(q)
    return render(request,'irondecine/contactus.html',{
        # 'message_sent': True,
        'updateddata':jeell
    })
# def contactuspage(request):
#     if request.method == 'POST':
        
#         s=countactusforms(request.POST)
#         if s.is_valid:
            
#             try:
#                 s.save()
                
#                 return redirect('/countactusdata/')
            
#             except:
#                 return redirect('/error/')
#     else:
#         s=countactusforms()
#     contex={
#         's':s
#     }
#     return render(request, 'irondecine/contactus.html',contex)




# def countactusdatashow(request):
#     coundata=Countactus.objects.all()
#     countactusdatass={
#         'countactusdatas':coundata
#     }
     
#     return  render(request,'irondecine\countactusdata.html',countactusdatass)




# def updatecountactusdata(request,id):
#     up=Countactus.objects.get(id=id)
#     if request.method == 'POST':
        
#         sp=countactusforms(request.POST,instance=up)
#         if sp.is_valid:
#             sp.save()
#             return redirect('/countactusdata/')
            
            
#     else:
#         sp=countactusforms(instance=up)
#     contex={
#         'stu':sp
#     }
#     return render(request, 'irondecine/updateforcontactus.html',contex)

def countactuscsv(request):
    response =HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="contactus.csv"'
    writer= csv.writer(response)
    writer.writerow(['ID','NAME','PHONENO','EMAIL','MESSAGE'])
    for r in Countactus.objects.all():
        writer.writerow([r.id,r.name,r.phoneno,r.email,r.massage])
    return response

def countactusexcel(request):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = 'Countactus_Excel'

    sheet.append(['ID','NAME','PHONENO','EMAIL','MESSAGE'])
  
    for r in Countactus.objects.all():
        
        sheet.append([r.id,r.name,r.phoneno,r.email,r.massage])
    # sheet.append([r.id,r.name,r.des,r.images.path])
  
    response =HttpResponse(content_type='application/vnd.openexmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=Students_with_photos.xlsx'
    workbook.save(response)
    return response



@login_required(login_url='/userlogin/')
def mybookings(request):
    bookings = Booking.objects.filter(email=request.user.email)
    # bookings = Booking.objects.filter(user=request.user).order_by('-booked_at')
    return render(request, 'irondecine/mybookings.html', {'bookings': bookings})
