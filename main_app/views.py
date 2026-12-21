from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.forms import UserCreationForm
from .models import Announcement , DonationRequest
from .forms import AnnouncementForm, DonationRequestForm

from django.contrib.auth.views import LoginView



class CustomLoginView(LoginView):
    def get_success_url(self):
        next_url = self.get_redirect_url()
        if next_url:
            return next_url
        if self.request.user.is_staff:
            return '/announcements/mine/'
        return '/announcements/'
# Create your views here.
from django.contrib.auth.forms import UserCreationForm 
from django.views.generic import CreateView

def homepage(request):
    open_announcements = Announcement.objects.filter(is_open=True)
    return render(request, 'homepage.html', {
        'critical': open_announcements.filter(urgency='critical'),
        'urgent': open_announcements.filter(urgency='urgent'),
        'normal': open_announcements.filter(urgency='normal'),
    })


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"  # or your home

##
class HospitalOnlyMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff



##---------------------hospital announcment CRUD--------------------#
class AnnouncementListView (LoginRequiredMixin, ListView):
    model = Announcement  
    template_name = 'announcement_list.html'
    context_object_name = 'announcements'
    queryset = Announcement.objects.filter(is_open=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        open_announcements = Announcement.objects.filter(is_open=True)
        context['critical'] = open_announcements.filter(urgency='critical')
        context['urgent'] = open_announcements.filter(urgency='urgent')
        context['normal'] = open_announcements.filter(urgency='normal')
        return context


class AnnouncementDetailView(LoginRequiredMixin, DetailView):
    model = Announcement
    template_name = 'announcement_details.html'
    context_object_name = 'announcement'
    pk_url_kwarg = 'announcement_id'


class AnnouncementCreateView(HospitalOnlyMixin, CreateView):
    model = Announcement
    form_class = AnnouncementForm
    template_name = 'announcement_form.html'
    success_url = '/dashboard/'

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class AnnouncementUpdateView(HospitalOnlyMixin, UpdateView):
    model = Announcement
    form_class = AnnouncementForm
    template_name = 'announcement_form.html'
    pk_url_kwarg = 'announcement_id'
    success_url = '/dashboard/'

    def get_queryset(self):
        return Announcement.objects.filter(created_by=self.request.user)

class AnnouncementDeleteView(HospitalOnlyMixin, DeleteView):
    model = Announcement
    template_name = 'announcement_delete.html'
    pk_url_kwarg = 'announcement_id'
    success_url = '/dashboard/'

    def get_queryset(self):
        return Announcement.objects.filter(created_by=self.request.user)




@login_required
def dashboard(request):
    if request.user.is_staff:
        return render(request, 'hospital_dashboard.html', {
            'announcements': Announcement.objects.filter(created_by=request.user),
            'requests': DonationRequest.objects.filter(announcement__created_by=request.user),
        })
    return render(request, 'user_dashboard.html', {
        'announcements': Announcement.objects.filter(is_open=True),
        'my_requests': DonationRequest.objects.filter(donor=request.user),
    })



##---------------------Donation request CRUD---------------------#

class RequestListView (LoginRequiredMixin , ListView):
    model = DonationRequest
    template_name = 'request_list.html'
    context_object_name = 'requests'

    def get_queryset(self):
        return DonationRequest.objects.filter(donor = self.request.user)



class RequestDetailView(LoginRequiredMixin, DetailView):
    model = DonationRequest
    template_name = 'request_details.html'
    context_object_name = 'donation_request'
    pk_url_kwarg = 'request_id'

    def get_queryset(self):
        return DonationRequest.objects.filter(donor=self.request.user)



class RequestCreateView(LoginRequiredMixin, CreateView):
    model = DonationRequest
    form_class = DonationRequestForm
    template_name = 'request_form.html'
    success_url = '/requests/'

    def form_valid(self, form):
        announcement = get_object_or_404(Announcement, id=self.kwargs['announcement_id'], is_open=True)
        if DonationRequest.objects.filter(announcement=announcement, donor=self.request.user).exists():
            form.add_error(None, 'You already applied to this announcement.')
            return self.form_invalid(form)
        form.instance.announcement = announcement
        form.instance.donor = self.request.user
        
        return super().form_valid(form)


class RequestUpdateView (LoginRequiredMixin , UpdateView):
    model = DonationRequest
    form_class = DonationRequestForm
    template_name = 'request_form.html'
    pk_url_kwarg = 'request_id'
    success_url = '/requests/'
    
    def get_queryset(self):
        return DonationRequest.objects.filter(donor=self.request.user, status='pending')


class RequestDeleteView (LoginRequiredMixin, DeleteView):
    model = DonationRequest
    template_name = 'request_delete.html'
    pk_url_kwarg = 'request_id'
    success_url = '/requests/' 

    def get_queryset(self):
            return DonationRequest.objects.filter(donor=self.request.user, status='pending')


#hospital approves or rejects
@login_required
def update_request_status(request, request_id, new_status):
    donation_request = DonationRequest.objects.get(id=request_id)

    if request.user.is_staff and donation_request.announcement.created_by == request.user:
        if new_status in ['approved', 'rejected', 'completed']:
            donation_request.status = new_status
            donation_request.save()

    return redirect('/dashboard/')




class MyAnnouncementListView(HospitalOnlyMixin, ListView):
    model = Announcement
    template_name = 'my_announcements.html'
    context_object_name = 'announcements'

    def get_queryset(self):
        return Announcement.objects.filter(created_by=self.request.user)