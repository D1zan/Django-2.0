from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

    #function for index, every function you need to put request. That's all we sent to the function 