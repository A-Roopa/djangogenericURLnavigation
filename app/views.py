from django.shortcuts import render

# Create your views here.
def life(request):
    return render(request,'life.html')
def butterfly(request):
    return render(request,'butterfly.html')