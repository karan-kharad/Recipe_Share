from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):

    peopel = [
        {'name': 'karan', 'age': 21},
        {'name': 'sharvari', 'age': 20},
        {'name': 'shweta', 'age': 18},
        {'name': 'rucha', 'age': 19},
]

    return render(request, 'index.html',context={ 'page': home ,'people': peopel})

def about(request):
   context = {  'page': 'about'}
   return render(request, 'about.html',context)

def contact(request):
    context = {
        'page': 'contact'
    }
    return render(request, 'contact.html',context)


def success(request):
   return HttpResponse("<h1>Success!</h1>") 