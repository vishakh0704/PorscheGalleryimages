from django.shortcuts import render

def home(request):
    return render(request,'home.html')

def nineGT3(request):
    return render(request,'nineGT3.html')
