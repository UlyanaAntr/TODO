from django.shortcuts import render

def welcome(request):
    if request.user.is_authenticated:
        pass
    return render(request, 'Registration/index.html')


def register(request):
    pass

def sign_in(request):
    pass
    
