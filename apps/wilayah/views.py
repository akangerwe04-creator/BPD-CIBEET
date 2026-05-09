from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Dusun, RW, TPS


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_admin:
            messages.error(request, 'Akses ditolak.')
            return redirect('/')
        return view_func(request, *args, **kwargs)
    return wrapper


# ── Dusun ─────────────────────────────────────────────────────────────────────

@login_required
@admin_required
def dusun_list(request):
    dusun_list = Dusun.objects.all()
    return render(request, 'wilayah/dusun_list.html', {'dusun_list': dusun_list})


@login_required
@admin_required
def dusun_create(request):
    if request.method == 'POST':
        nama = request.POST.get('nama', '').strip()
        keterangan = request.POST.get('keterangan', '').strip()
        if nama:
            Dusun.objects.create(nama=nama, keterangan=keterangan)
            messages.success(request, 'Dusun berhasil ditambahkan.')
            return redirect('wilayah:dusun_list')
    return render(request, 'wilayah/dusun_form.html', {'title': 'Tambah Dusun'})


@login_required
@admin_required
def dusun_update(request, pk):
    dusun = get_object_or_404(Dusun, pk=pk)
    if request.method == 'POST':
        dusun.nama = request.POST.get('nama', dusun.nama).strip()
        dusun.keterangan = request.POST.get('keterangan', '').strip()
        dusun.save()
        messages.success(request, 'Dusun berhasil diperbarui.')
        return redirect('wilayah:dusun_list')
    return render(request, 'wilayah/dusun_form.html', {'title': 'Edit Dusun', 'object': dusun})


@login_required
@admin_required
def dusun_delete(request, pk):
    dusun = get_object_or_404(Dusun, pk=pk)
    if request.method == 'POST':
        dusun.delete()
        messages.success(request, 'Dusun berhasil dihapus.')
        return redirect('wilayah:dusun_list')
    return render(request, 'wilayah/dusun_confirm_delete.html', {'object': dusun})


# ── RW ────────────────────────────────────────────────────────────────────────

@login_required
@admin_required
def rw_list(request):
    rw_list = RW.objects.select_related('dusun').all()
    return render(request, 'wilayah/rw_list.html', {'rw_list': rw_list})


@login_required
@admin_required
def rw_create(request):
    dusun_list = Dusun.objects.all()
    if request.method == 'POST':
        nomor = request.POST.get('nomor', '').strip()
        dusun_id = request.POST.get('dusun')
        keterangan = request.POST.get('keterangan', '').strip()
        if nomor and dusun_id:
            dusun = get_object_or_404(Dusun, pk=dusun_id)
            RW.objects.create(nomor=nomor, dusun=dusun, keterangan=keterangan)
            messages.success(request, 'RW berhasil ditambahkan.')
            return redirect('wilayah:rw_list')
    return render(request, 'wilayah/rw_form.html', {'title': 'Tambah RW', 'dusun_list': dusun_list})


@login_required
@admin_required
def rw_update(request, pk):
    rw = get_object_or_404(RW, pk=pk)
    dusun_list = Dusun.objects.all()
    if request.method == 'POST':
        rw.nomor = request.POST.get('nomor', rw.nomor).strip()
        dusun_id = request.POST.get('dusun')
        if dusun_id:
            rw.dusun = get_object_or_404(Dusun, pk=dusun_id)
        rw.keterangan = request.POST.get('keterangan', '').strip()
        rw.save()
        messages.success(request, 'RW berhasil diperbarui.')
        return redirect('wilayah:rw_list')
    return render(request, 'wilayah/rw_form.html', {'title': 'Edit RW', 'object': rw, 'dusun_list': dusun_list})


@login_required
@admin_required
def rw_delete(request, pk):
    rw = get_object_or_404(RW, pk=pk)
    if request.method == 'POST':
        rw.delete()
        messages.success(request, 'RW berhasil dihapus.')
        return redirect('wilayah:rw_list')
    return render(request, 'wilayah/rw_confirm_delete.html', {'object': rw})


# ── TPS ───────────────────────────────────────────────────────────────────────

@login_required
@admin_required
def tps_list(request):
    tps_list = TPS.objects.select_related('dusun').all()
    return render(request, 'wilayah/tps_list.html', {'tps_list': tps_list})


@login_required
@admin_required
def tps_create(request):
    dusun_list = Dusun.objects.all()
    if request.method == 'POST':
        nomor = request.POST.get('nomor')
        dusun_id = request.POST.get('dusun')
        dpt_wilayah = request.POST.get('dpt_wilayah', 0)
        dpt_perempuan = request.POST.get('dpt_perempuan', 0)
        keterangan = request.POST.get('keterangan', '').strip()
        if nomor and dusun_id:
            dusun = get_object_or_404(Dusun, pk=dusun_id)
            TPS.objects.create(
                nomor=nomor, dusun=dusun,
                dpt_wilayah=dpt_wilayah, dpt_perempuan=dpt_perempuan,
                keterangan=keterangan,
            )
            messages.success(request, 'TPS berhasil ditambahkan.')
            return redirect('wilayah:tps_list')
    return render(request, 'wilayah/tps_form.html', {'title': 'Tambah TPS', 'dusun_list': dusun_list})


@login_required
@admin_required
def tps_update(request, pk):
    tps = get_object_or_404(TPS, pk=pk)
    dusun_list = Dusun.objects.all()
    if request.method == 'POST':
        tps.nomor = request.POST.get('nomor', tps.nomor)
        dusun_id = request.POST.get('dusun')
        if dusun_id:
            tps.dusun = get_object_or_404(Dusun, pk=dusun_id)
        tps.dpt_wilayah = request.POST.get('dpt_wilayah', tps.dpt_wilayah)
        tps.dpt_perempuan = request.POST.get('dpt_perempuan', tps.dpt_perempuan)
        tps.keterangan = request.POST.get('keterangan', '').strip()
        tps.save()
        messages.success(request, 'TPS berhasil diperbarui.')
        return redirect('wilayah:tps_list')
    return render(request, 'wilayah/tps_form.html', {'title': 'Edit TPS', 'object': tps, 'dusun_list': dusun_list})


@login_required
@admin_required
def tps_delete(request, pk):
    tps = get_object_or_404(TPS, pk=pk)
    if request.method == 'POST':
        tps.delete()
        messages.success(request, 'TPS berhasil dihapus.')
        return redirect('wilayah:tps_list')
    return render(request, 'wilayah/tps_confirm_delete.html', {'object': tps})
