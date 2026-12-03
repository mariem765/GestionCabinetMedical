from django.shortcuts import render 
from django.http import HttpResponse
def index(request):
    return HttpResponse("You are looking to the index page.")

 def affiche(request):
    context = {'classe': "3A33",}
    return render(request, 'affiche.html', context) 
