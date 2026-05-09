from django.urls import path
from . import views

app_name = 'wilayah'

urlpatterns = [
    # Dusun
    path('dusun/', views.dusun_list, name='dusun_list'),
    path('dusun/buat/', views.dusun_create, name='dusun_create'),
    path('dusun/<int:pk>/edit/', views.dusun_update, name='dusun_update'),
    path('dusun/<int:pk>/hapus/', views.dusun_delete, name='dusun_delete'),
    # RW
    path('rw/', views.rw_list, name='rw_list'),
    path('rw/buat/', views.rw_create, name='rw_create'),
    path('rw/<int:pk>/edit/', views.rw_update, name='rw_update'),
    path('rw/<int:pk>/hapus/', views.rw_delete, name='rw_delete'),
    # TPS
    path('tps/', views.tps_list, name='tps_list'),
    path('tps/buat/', views.tps_create, name='tps_create'),
    path('tps/<int:pk>/edit/', views.tps_update, name='tps_update'),
    path('tps/<int:pk>/hapus/', views.tps_delete, name='tps_delete'),
]
