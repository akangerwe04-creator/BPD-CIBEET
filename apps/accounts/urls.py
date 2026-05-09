from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('akun/', views.akun_list, name='akun_list'),
    path('akun/buat/', views.akun_create, name='akun_create'),
    path('akun/<int:pk>/edit/', views.akun_update, name='akun_update'),
    path('akun/<int:pk>/hapus/', views.akun_delete, name='akun_delete'),
]
