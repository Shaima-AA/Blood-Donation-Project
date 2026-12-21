from django.urls import path
from . import views


urlpatterns = [
    path('', views.homepage),
    path('auth/sign-up/', views.SignUpView.as_view()),
    path('announcements/', views.AnnouncementListView.as_view()),
    path('announcements/create/', views.AnnouncementCreateView.as_view()),
    path('announcements/<int:announcement_id>/', views.AnnouncementDetailView.as_view()),
    path('announcements/<int:announcement_id>/update/', views.AnnouncementUpdateView.as_view()),
    path('announcements/<int:announcement_id>/delete/', views.AnnouncementDeleteView.as_view()),
    path('dashboard/', views.dashboard),



    path('announcements/<int:announcement_id>/apply/', views.RequestCreateView.as_view()),
    path('requests/', views.RequestListView.as_view()),
    path('requests/<int:request_id>/', views.RequestDetailView.as_view()),
    path('requests/<int:request_id>/update/', views.RequestUpdateView.as_view()),
    path('requests/<int:request_id>/delete/', views.RequestDeleteView.as_view()),
    
    path('requests/<int:request_id>/<str:new_status>/', views.update_request_status),
    path('announcements/mine/', views.MyAnnouncementListView.as_view()),

    path('auth/login/', views.CustomLoginView.as_view()),
]
