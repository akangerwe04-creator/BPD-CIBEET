from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Kandidat
from apps.wilayah.models import Dusun


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_admin:
            messages.error(request, 'Akses ditolak.')
            return redirect('/')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
@admin_required
def kandidat_list(request):
    kandidat_list = Kandidat.objects.select_related('dusun').all()
    return render(request, 'kandidat/kandidat_list.html', {'kandidat_list': kandidat_list})


@login_required
@admin_required
def kandidat_create(request):
    dusun_list = Dusun.objects.all()
    if request.method == 'POST':
        nomor_urut = request.POST.get('nomor_urut')
        nama = request.POST.get('nama', '').strip()
        kategori = request.POST.get('kategori')
        dusun_id = request.POST.get('dusun') or None
        keterangan = request.POST.get('keterangan', '').strip()
        foto = request.FILES.get('foto')
        if nomor_urut and nama and kategori:
            dusun = get_object_or_404(Dusun, pk=dusun_id) if dusun_id else None
            Kandidat.objects.create(
                nomor_urut=nomor_urut, nama=nama, kategori=kategori,
                dusun=dusun, keterangan=keterangan, foto=foto,
            )
            messages.success(request, 'Kandidat berhasil ditambahkan.')
            return redirect('kandidat:kandidat_list')
    return render(request, 'kandidat/kandidat_form.html', {
        'title': 'Tambah Kandidat',
        'dusun_list': dusun_list,
        'kategori_choices': Kandidat.KATEGORI_CHOICES,
    })


@login_required
@admin_required
def kandidat_update(request, pk):
    kandidat = get_object_or_404(Kandidat, pk=pk)
    dusun_list = Dusun.objects.all()
    if request.method == 'POST':
        kandidat.nomor_urut = request.POST.get('nomor_urut', kandidat.nomor_urut)
        kandidat.nama = request.POST.get('nama', kandidat.nama).strip()
        kandidat.kategori = request.POST.get('kategori', kandidat.kategori)
        dusun_id = request.POST.get('dusun') or None
        kandidat.dusun = get_object_or_404(Dusun, pk=dusun_id) if dusun_id else None
        kandidat.keterangan = request.POST.get('keterangan', '').strip()
        if request.FILES.get('foto'):
            kandidat.foto = request.FILES['foto']
        kandidat.aktif = 'aktif' in request.POST
        kandidat.save()
        messages.success(request, 'Kandidat berhasil diperbarui.')
        return redirect('kandidat:kandidat_list')
    return render(request, 'kandidat/kandidat_form.html', {
        'title': 'Edit Kandidat',
        'object': kandidat,
        'dusun_list': dusun_list,
        'kategori_choices': Kandidat.KATEGORI_CHOICES,
    })


@login_required
@admin_required
def kandidat_delete(request, pk):
    kandidat = get_object_or_404(Kandidat, pk=pk)
    if request.method == 'POST':
        kandidat.delete()
        messages.success(request, 'Kandidat berhasil dihapus.')
        return redirect('kandidat:kandidat_list')
    return render(request, 'kandidat/kandidat_confirm_delete.html', {'object': kandidat})
