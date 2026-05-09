from django.urls import path
from . import views

app_name = 'kandidat'

urlpatterns = [
    path('', views.kandidat_list, name='kandidat_list'),
    path('buat/', views.kandidat_create, name='kandidat_create'),
    path('<int:pk>/edit/', views.kandidat_update, name='kandidat_update'),
    path('<int:pk>/hapus/', views.kandidat_delete, name='kandidat_delete'),
]
