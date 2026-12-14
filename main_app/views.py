from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.forms import UserCreationForm
from models import Announcement , DonationRequest


from .models import Announcement, DonationRequest


# Create your views here.
from django.contrib.auth.forms import UserCreationForm 
from django.views.generic import CreateView

def homepage(request):
    latest = Announcement.objects.filter(is_open=True)[:3]
    return render(request, 'homepage.html', {'announcements': latest})


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/login"  # or your home

##
class HospitalOnlyMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff



#hospital announcment CRUD
class AnnouncementListView (LoginRequiredMixin, ListView):
    model : Announcement 
    template_name = 'announcement_list.html'
    