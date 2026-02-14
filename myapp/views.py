from django.shortcuts import render,redirect
from .forms import *
from .models import Task

# Create your views here.
def home_page(request):
    obj=Task.objects.all()
    if 'status' in request.GET:
        status=request.GET['status']
        if status:
            obj=obj.filter(status=status).order_by('due_date')
    return render(request,'home.html',{'obj':obj})

def create_item(request):
    if request.method=='POST':
        form=Create_Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=Create_Form()
    return render(request,'create.html',{'form':form})

def edit_item(request,id):
    obj=Task.objects.get(id=id)
    if request.method=='POST':
        form=Create_Form(request.POST,instance=obj)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=Create_Form(instance=obj)
    return render(request,'create.html',{'form':form})

def delete_item(request, id):
    obj=Task.objects.get(id=id)
    obj.delete()
    return redirect('home')
def confirmation(request,id):
    item=id
    return render(request,'delete.html',{'item':item})