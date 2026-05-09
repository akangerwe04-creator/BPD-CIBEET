from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from django.db import transaction

from .models import RekapTPS, DetailRekap
from apps.wilayah.models import TPS
from apps.kandidat.models import Kandidat


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_admin:
            messages.error(request, 'Akses ditolak.')
            return redirect('rekap:beranda')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
def beranda(request):
    user = request.user
    if user.is_admin:
        # Admin: quick count dashboard
        rekap_list = RekapTPS.objects.select_related('tps', 'tps__dusun').prefetch_related('detail_set__kandidat').all()
        tps_list = TPS.objects.select_related('dusun').all()
        kandidat_wilayah = Kandidat.objects.filter(kategori='WILAYAH', aktif=True).order_by('nomor_urut')
        kandidat_perempuan = Kandidat.objects.filter(kategori='PEREMPUAN', aktif=True).order_by('nomor_urut')

        # Aggregate votes
        from django.db.models import Sum
        wilayah_totals = {}
        perempuan_totals = {}
        for k in kandidat_wilayah:
            total = DetailRekap.objects.filter(
                kandidat=k, rekap__status__in=['SUBMITTED', 'LOCKED']
            ).aggregate(total=Sum('jumlah_suara'))['total'] or 0
            wilayah_totals[k.pk] = total
        for k in kandidat_perempuan:
            total = DetailRekap.objects.filter(
                kandidat=k, rekap__status__in=['SUBMITTED', 'LOCKED']
            ).aggregate(total=Sum('jumlah_suara'))['total'] or 0
            perempuan_totals[k.pk] = total

        context = {
            'rekap_list': rekap_list,
            'tps_list': tps_list,
            'kandidat_wilayah': kandidat_wilayah,
            'kandidat_perempuan': kandidat_perempuan,
            'wilayah_totals': wilayah_totals,
            'perempuan_totals': perempuan_totals,
        }
        return render(request, 'rekap/admin_dashboard.html', context)
    else:
        # KPPS: beranda for their TPS
        tps = user.tps
        if not tps:
            messages.warning(request, 'Akun Anda belum ditugaskan ke TPS manapun.')
            return render(request, 'rekap/kpps_beranda.html', {'tps': None})

        rekap_wilayah, _ = RekapTPS.objects.get_or_create(tps=tps, kategori='WILAYAH')
        rekap_perempuan, _ = RekapTPS.objects.get_or_create(tps=tps, kategori='PEREMPUAN')

        context = {
            'tps': tps,
            'rekap_wilayah': rekap_wilayah,
            'rekap_perempuan': rekap_perempuan,
        }
        return render(request, 'rekap/kpps_beranda.html', context)


@login_required
def input_wilayah(request):
    user = request.user
    if not user.tps:
        messages.error(request, 'Akun Anda belum ditugaskan ke TPS.')
        return redirect('rekap:beranda')

    tps = user.tps
    rekap, _ = RekapTPS.objects.get_or_create(tps=tps, kategori='WILAYAH')

    if rekap.is_submitted:
        messages.warning(request, 'Data sudah disubmit dan tidak dapat diubah.')
        return redirect('rekap:beranda')

    # Kandidat wilayah for this TPS's dusun
    kandidat_list = Kandidat.objects.filter(
        kategori='WILAYAH', aktif=True, dusun=tps.dusun
    ).order_by('nomor_urut')

    if request.method == 'POST':
        suara_sah = int(request.POST.get('suara_sah', 0))
        suara_tidak_sah = int(request.POST.get('suara_tidak_sah', 0))
        total = suara_sah + suara_tidak_sah

        if total > tps.dpt_wilayah:
            messages.error(request, f'Total suara ({total}) melebihi DPT wilayah ({tps.dpt_wilayah}).')
            return redirect('rekap:input_wilayah')

        with transaction.atomic():
            rekap.suara_sah = suara_sah
            rekap.suara_tidak_sah = suara_tidak_sah
            if request.FILES.get('foto_c1'):
                rekap.foto_c1 = request.FILES['foto_c1']
            rekap.save()

            for kandidat in kandidat_list:
                jumlah = int(request.POST.get(f'kandidat_{kandidat.pk}', 0))
                DetailRekap.objects.update_or_create(
                    rekap=rekap, kandidat=kandidat,
                    defaults={'jumlah_suara': jumlah},
                )

        messages.success(request, 'Data suara wilayah berhasil disimpan.')
        return redirect('rekap:review')

    # Pre-fill existing data
    existing = {d.kandidat_id: d.jumlah_suara for d in rekap.detail_set.all()}
    context = {
        'tps': tps,
        'rekap': rekap,
        'kandidat_list': kandidat_list,
        'existing': existing,
    }
    return render(request, 'rekap/input_wilayah.html', context)


@login_required
def input_perempuan(request):
    user = request.user
    if not user.tps:
        messages.error(request, 'Akun Anda belum ditugaskan ke TPS.')
        return redirect('rekap:beranda')

    tps = user.tps
    rekap, _ = RekapTPS.objects.get_or_create(tps=tps, kategori='PEREMPUAN')

    if rekap.is_submitted:
        messages.warning(request, 'Data sudah disubmit dan tidak dapat diubah.')
        return redirect('rekap:beranda')

    kandidat_list = Kandidat.objects.filter(
        kategori='PEREMPUAN', aktif=True
    ).order_by('nomor_urut')

    if request.method == 'POST':
        suara_sah = int(request.POST.get('suara_sah', 0))
        suara_tidak_sah = int(request.POST.get('suara_tidak_sah', 0))
        total = suara_sah + suara_tidak_sah

        if total > tps.dpt_perempuan:
            messages.error(request, f'Total suara ({total}) melebihi DPT perempuan ({tps.dpt_perempuan}).')
            return redirect('rekap:input_perempuan')

        with transaction.atomic():
            rekap.suara_sah = suara_sah
            rekap.suara_tidak_sah = suara_tidak_sah
            if request.FILES.get('foto_c1'):
                rekap.foto_c1 = request.FILES['foto_c1']
            rekap.save()

            for kandidat in kandidat_list:
                jumlah = int(request.POST.get(f'kandidat_{kandidat.pk}', 0))
                DetailRekap.objects.update_or_create(
                    rekap=rekap, kandidat=kandidat,
                    defaults={'jumlah_suara': jumlah},
                )

        messages.success(request, 'Data suara perempuan berhasil disimpan.')
        return redirect('rekap:review')

    existing = {d.kandidat_id: d.jumlah_suara for d in rekap.detail_set.all()}
    context = {
        'tps': tps,
        'rekap': rekap,
        'kandidat_list': kandidat_list,
        'existing': existing,
    }
    return render(request, 'rekap/input_perempuan.html', context)


@login_required
def review(request):
    user = request.user
    if not user.tps:
        messages.error(request, 'Akun Anda belum ditugaskan ke TPS.')
        return redirect('rekap:beranda')

    tps = user.tps
    rekap_wilayah, _ = RekapTPS.objects.get_or_create(tps=tps, kategori='WILAYAH')
    rekap_perempuan, _ = RekapTPS.objects.get_or_create(tps=tps, kategori='PEREMPUAN')

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'submit':
            with transaction.atomic():
                for rekap in [rekap_wilayah, rekap_perempuan]:
                    if rekap.status == 'DRAFT':
                        rekap.status = 'SUBMITTED'
                        rekap.submitted_at = timezone.now()
                        rekap.submitted_by = user
                        rekap.save()
            messages.success(request, 'Data berhasil disubmit.')
        return redirect('rekap:beranda')

    context = {
        'tps': tps,
        'rekap_wilayah': rekap_wilayah,
        'rekap_perempuan': rekap_perempuan,
        'detail_wilayah': rekap_wilayah.detail_set.select_related('kandidat').all(),
        'detail_perempuan': rekap_perempuan.detail_set.select_related('kandidat').all(),
    }
    return render(request, 'rekap/review.html', context)


@login_required
@admin_required
def crosscheck(request):
    rekap_list = RekapTPS.objects.select_related(
        'tps', 'tps__dusun', 'submitted_by'
    ).prefetch_related('detail_set__kandidat').filter(
        status__in=['SUBMITTED', 'LOCKED']
    ).order_by('tps__nomor', 'kategori')

    if request.method == 'POST':
        rekap_id = request.POST.get('rekap_id')
        action = request.POST.get('action')
        rekap = get_object_or_404(RekapTPS, pk=rekap_id)
        if action == 'lock':
            rekap.status = 'LOCKED'
            rekap.save()
            messages.success(request, f'Rekap {rekap} berhasil dikunci.')
        elif action == 'unlock':
            rekap.status = 'SUBMITTED'
            rekap.save()
            messages.success(request, f'Rekap {rekap} berhasil dibuka.')
        return redirect('rekap:crosscheck')

    return render(request, 'rekap/crosscheck.html', {'rekap_list': rekap_list})
