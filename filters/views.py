from django.shortcuts import render

# Create your views here.

def filters_char(request):
    d={'data':'This is the Data of the user','c':10,'c1':1}
    return render(request,'filters_char.html',d)

def filters_date(request):
    import datetime
    dt=datetime.datetime.now()
    d={'dt':dt}
    return render(request,'filters_date.html',d)

def userdefine_filters(request):
    d={'data':'this is the data from the user'}
    return render(request,'userdefine_filters.html',d)