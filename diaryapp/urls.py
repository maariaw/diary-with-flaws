from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('browse/', views.viewDiary, name='browse'),
    path('browse/<int:diarypage_id>/', views.viewDiaryPage, name='view_page'),
    path('add/', views.addDiaryPage),
]
