from django.urls import path
from app import views
urlpatterns = [
   path ('hyd/', views.hyd),
   path ('ten/', views.karna),
   path ('ban/', views.ten),
   path ('maha/', views.Maha),
    path('maha/', views.Bang),
]
