from django.shortcuts import render

def home(request):
    return render(request, 'legends/home.html')

def list_legends(request):
    return render(request, 'legends/list.html')

def detail_page(request):
    return render(request, 'legends/detail.html')
    
       

