from django.shortcuts import render

# Create your views here.
from django.contrib.auth.forms import UserCreationForm 
from django.views.generic import CreateView


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/login"  # or your home
