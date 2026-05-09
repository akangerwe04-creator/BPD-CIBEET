from django.urls import path
from . import views

app_name = 'rekap'

urlpatterns = [
    path('beranda/', views.beranda, name='beranda'),
    path('input/wilayah/', views.input_wilayah, name='input_wilayah'),
    path('input/perempuan/', views.input_perempuan, name='input_perempuan'),
    path('review/', views.review, name='review'),
    path('crosscheck/', views.crosscheck, name='crosscheck'),
]
