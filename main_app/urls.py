from django.urls import path
from . import views


urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('auth/sign-up/', views.SignUpView.as_view(), name='signup'),
    path('announcements/', views.AnnouncementListView.as_view(), name='announcement_list'),
    path('announcements/create/', views.AnnouncementCreateView.as_view(), name='announcement_create'),
    path('announcements/<int:announcement_id>/', views.AnnouncementDetailView.as_view(), name='announcement_details'),
    path('announcements/<int:announcement_id>/update/', views.AnnouncementUpdateView.as_view(), name='announcement_update'),
    path('announcements/<int:announcement_id>/delete/', views.AnnouncementDeleteView.as_view(), name='announcement_delete'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
