from django.urls import path
from . import views

app_name = 'pemilih'

urlpatterns = [
    path('', views.pemilih_list, name='pemilih_list'),
    path('import/', views.pemilih_import, name='pemilih_import'),
]
