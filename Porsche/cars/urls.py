from django.contrib import admin
from django.urls import path
from cars import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.home, name='home'),
    path('nineGT3/',views.nineGT3, name='nineGT3'),
]