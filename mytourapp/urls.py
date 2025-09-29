from django.urls import path
from . views import *
from . import views

urlpatterns = [

    path('create/',TourismCreateView.as_view(),name='created'),
    path('detail/<int:pk>/',TourismDetail.as_view(),name='detailed'),
    path('update/<int:pk>/',TourismUpdateView.as_view(),name='updated'),
    path('delete/<int:pk>/',TourismDelete.as_view(),name='deleted'),
    path('search/<str:place_name>/',TourismSearchViewSet.as_view(),name='searched'),
    path('createtourism/',views.create_tourism,name='createdtourism'),
    path('fetch_tourism/<int:id>/',views.tourism_fetch,name='fetchedtourism'),
    path('update_tourism/<int:id>/',views.update_tourism,name='updatedtourism'),
    path('delete_tourism/<int:id>/',views.tourism_delete,name='deletedtourism'),
    path('',views.index,name='index'),
    path('update_detail/<int:id>/',views.update_detail,name='updateddetail')

]