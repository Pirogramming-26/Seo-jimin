from django.contrib.auth import login                     
from django.contrib.auth.views import LoginView, LogoutView  
from django.shortcuts import redirect, render             
from .forms import CustomUserCreationForm             


def signup(request):                                     
    if request.method == "POST":                          
        form = CustomUserCreationForm(request.POST)       
        if form.is_valid():                             
            user = form.save()                          
            login(request, user)                          
            return redirect("ideas:idea_list")            
    else:                                                 
        form = CustomUserCreationForm()                  
    return render(request, "accounts/signup.html", {"form": form})  


class CustomLoginView(LoginView):                         
    template_name = "accounts/login.html"                


class CustomLogoutView(LogoutView):                      
    pass                                                  