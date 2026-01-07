from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('ms1/', views.ms1, name='ms1'),
    path('ms2/', views.ms2, name='ms2'),
    path('ms3/', views.ms3, name='ms3'),

    path('create/<str:ms>/', views.createcar, name='createcar'),
    path('create/save/<str:ms>/', views.createcarsave, name='createcarsave'),

    path('read/<str:ms>/', views.readcar, name='readcar'),

    path('update/', views.updatecar, name='updatecar'),
    path('delete/', views.deletecar, name='deletecar'),
    path('search/', views.searchcar, name='searchcar'),
]
