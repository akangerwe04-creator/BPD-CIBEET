import io
from django.db import models
from django.core.files.base import ContentFile
from apps.wilayah.models import TPS
from apps.kandidat.models import Kandidat


def compress_image(image_field, max_size_kb=2048):
    """Compress image to stay under max_size_kb."""
    try:
        from PIL import Image
        img = Image.open(image_field)
        if img.mode in ('RGBA', 'P'):
            img = img.convert('RGB')
        output = io.BytesIO()
        quality = 85
        img.save(output, format='JPEG', quality=quality, optimize=True)
        while output.tell() > max_size_kb * 1024 and quality > 20:
            quality -= 10
            output = io.BytesIO()
            img.save(output, format='JPEG', quality=quality, optimize=True)
        output.seek(0)
        return output
    except Exception:
        return None


class RekapTPS(models.Model):
    """Header rekap per TPS per kategori."""
    KATEGORI_CHOICES = [
        ('WILAYAH', 'Keterwakilan Wilayah'),
        ('PEREMPUAN', 'Keterwakilan Perempuan'),
    ]
    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('SUBMITTED', 'Submitted'),
        ('LOCKED', 'Terkunci'),
    ]

    tps = models.ForeignKey(TPS, on_delete=models.CASCADE, related_name='rekap_set', verbose_name='TPS')
    kategori = models.CharField(max_length=10, choices=KATEGORI_CHOICES, verbose_name='Kategori')
    suara_sah = models.PositiveIntegerField(default=0, verbose_name='Suara Sah')
    suara_tidak_sah = models.PositiveIntegerField(default=0, verbose_name='Suara Tidak Sah')
    foto_c1 = models.ImageField(upload_to='c1/', blank=True, null=True, verbose_name='Foto C1 Plano')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='DRAFT', verbose_name='Status')
    submitted_at = models.DateTimeField(null=True, blank=True, verbose_name='Waktu Submit')
    submitted_by = models.ForeignKey(
        'accounts.User', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='rekap_submitted', verbose_name='Disubmit oleh',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Rekap TPS'
        verbose_name_plural = 'Rekap TPS'
        unique_together = ('tps', 'kategori')
        ordering = ['tps', 'kategori']

    def __str__(self):
        return f'Rekap {self.tps} - {self.get_kategori_display()} [{self.status}]'

    @property
    def total_suara(self):
        return self.suara_sah + self.suara_tidak_sah

    @property
    def is_locked(self):
        return self.status == 'LOCKED'

    @property
    def is_submitted(self):
        return self.status in ('SUBMITTED', 'LOCKED')

    def save(self, *args, **kwargs):
        # Compress foto_c1 if new file uploaded
        if self.foto_c1 and hasattr(self.foto_c1, 'file'):
            try:
                compressed = compress_image(self.foto_c1)
                if compressed:
                    filename = self.foto_c1.name.rsplit('/', 1)[-1]
                    if not filename.lower().endswith('.jpg'):
                        filename = filename.rsplit('.', 1)[0] + '.jpg'
                    self.foto_c1.save(filename, ContentFile(compressed.read()), save=False)
            except Exception:
                pass
        super().save(*args, **kwargs)


class DetailRekap(models.Model):
    """Suara per kandidat per rekap TPS."""
    rekap = models.ForeignKey(RekapTPS, on_delete=models.CASCADE, related_name='detail_set', verbose_name='Rekap')
    kandidat = models.ForeignKey(Kandidat, on_delete=models.CASCADE, related_name='detail_rekap', verbose_name='Kandidat')
    jumlah_suara = models.PositiveIntegerField(default=0, verbose_name='Jumlah Suara')

    class Meta:
        verbose_name = 'Detail Rekap'
        verbose_name_plural = 'Detail Rekap'
        unique_together = ('rekap', 'kandidat')
        ordering = ['kandidat__nomor_urut']

    def __str__(self):
        return f'{self.rekap} - {self.kandidat}: {self.jumlah_suara}'
