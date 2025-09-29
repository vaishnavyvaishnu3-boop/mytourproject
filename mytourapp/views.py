from django.shortcuts import render,redirect
from . models import *
from . serializers import *
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .forms import TourismForm
import requests
from django.contrib import messages
from django.core.paginator import Paginator,EmptyPage,InvalidPage




class TourismCreateView(generics.ListCreateAPIView):
    queryset=Tourism.objects.all()
    serializer_class=TourismSerializers
    permission_classes = [AllowAny]

class TourismDetail(generics.RetrieveAPIView):
    queryset = Tourism.objects.all()
    serializer_class = TourismSerializers

class TourismUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Tourism.objects.all()
    serializer_class = TourismSerializers

class TourismDelete(generics.DestroyAPIView):
    queryset = Tourism.objects.all()
    serializer_class = TourismSerializers

class TourismSearchViewSet(generics.ListAPIView):
    queryset = Tourism.objects.all()
    serializer_class = TourismSerializers

    def get_queryset(self):
        place_name=self.kwargs.get('place_name')
        return Tourism.objects.filter(place_name__icontains=place_name)

def create_tourism(request):
    if request.method=='POST':
        form=TourismForm(request.POST,request.FILES)
        if form.is_valid():
            try:
                form.save()
                api_url='http://127.0.0.1:8000/create/'
                data=form.cleaned_data
                print(data)

                response=requests.post(api_url, data=data,files={'image':request.FILES['image']})
                if response.status_code==400:
                    messages.success(request,'Successfull')
                else:
                    messages.error(request,f'Error{response.status_code}')
            except requests.RequestException as e:
                messages.error(request,f'Error during API request {str(e)}')
        else:
            messages.error(request,'Form is not valid')
    else:
        form=TourismForm()
    return render(request,'created.html',{'form':form})


def update_detail(request,id):
    api_url=f'http://127.0.0.1:8000/detail/{id}'
    response=requests.get(api_url)
    if response.status_code==200:
        data=response.json()
    return render(request,'updated.html',{'tourism':data})

def update_tourism(request,id):
    if request.method=='POST':
        Place_name=request.POST['place_name']
        District=request.POST['district']
        State=request.POST['state']
        Nation=request.POST['nation']
        Weather=request.POST['weather']
        print('Image url',request.FILES.get('image'))
        Description=request.POST['description']
        api_url=f'http://127.0.0.1:8000/update/{id}'
        data={
            'place_name':Place_name,
            'district':District,
            'state':State,
            'nation':Nation,
            'weather':Weather,
            'description':Description
        }
        files={'image':request.FILES.get('image')}
        response=requests.put(api_url,data=data,files=files)
        if response.status_code==200:
            messages.success(request,'Updated Successfully')
            return redirect('/')
        else:
            messages.error(request,'Error Submitting data to the REST API:{response.status_code}')
    return render(request,'updated.html')


def index(request):
    if request.method=='POST':
        search=request.POST['search']
        api_url=f'http://127.0.0.1:8000/search/{search}/'
        try:
            response=requests.get(api_url)
            print(response.status_code)
            if response.status_code==200:
                data=response.json()
            else:
                data=None
        except requests.RequestException as e:
            data=None
        return render(request,'index.html',{'data':data})
    else:
        api_url='http://127.0.0.1:8000/create/'
        try:
            response=requests.get(api_url)
            if response.status_code==200:
                data=response.json()
                original_data=data
                paginator=Paginator(original_data,6)
                try:
                    page=int(request.GET.get('page',1))
                except:
                    page=1
                try:
                    tourism=paginator.page(page)
                except (EmptyPage,InvalidPage):
                    tourism=Paginator.page(paginator.num_pages)
                    context={'original_data':original_data,'tourism':tourism}
                    return render(request,'index.html',context)
            else:
                return render(request,'index.html',{'error_message':f'Error: {response.status_code}'})
        except requests.RequestException as e:
            return render(request,'index.html',{'error_message':f'Error:{str(e)}'})
    return render(request,'index.html')

def tourism_fetch(request,id):
    api_url = f'http://127.0.0.1:8000/detail/{id}/'
    response = requests.get(api_url)
    if response.status_code == 200:
        data = response.json()
        return render(request, 'fetch.html', {'tourism': data})
    return render(request,'fetch.html')


def tourism_delete(request,id):
    api_url=f'http://127.0.0.1:8000/delete/{id}'
    response=requests.delete(api_url)
    if response.status_code==200:
        print(f'Item with id {id} has been deleted')
        return redirect('/')
    else:
        print(f'Failed to delete item. status code {response.status_code}')
    return render(request,'delete.html')


