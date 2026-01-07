from django.urls import path
from cars import views

urlpatterns = [
    path('cars', views.cars),
    path('cars/<int:id>', views.car_update),
    path('cars/search', views.car_search),
]
