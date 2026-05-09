from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('ADMIN', 'Admin'),
        ('KPPS', 'KPPS'),
    ]

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='KPPS')
    tps = models.ForeignKey(
        'wilayah.TPS',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='petugas',
        verbose_name='TPS Tugas',
    )

    class Meta:
        verbose_name = 'Pengguna'
        verbose_name_plural = 'Pengguna'

    def __str__(self):
        return f'{self.username} ({self.get_role_display()})'

    @property
    def is_admin(self):
        return self.role == 'ADMIN'

    @property
    def is_kpps(self):
        return self.role == 'KPPS'
