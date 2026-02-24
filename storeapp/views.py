from django.shortcuts import render

# Create your views here.




from django.shortcuts import render

def index(request):
    return render(request, 'storeapp/index.html')

def services(request):
    return render(request, 'storeapp/services.html')

def gallery(request):
    return render(request, 'storeapp/gallery.html')


