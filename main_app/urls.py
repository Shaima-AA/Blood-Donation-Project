from django.urls import path
from . import views


urlpatterns = [
    path('', views.homepage),
    path('auth/sign-up/', views.SignUpView.as_view()),

    
    

   
]
