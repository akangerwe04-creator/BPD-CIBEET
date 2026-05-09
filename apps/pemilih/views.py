import csv
import io

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

try:
    import openpyxl
    OPENPYXL_AVAILABLE = True
except ImportError:
    OPENPYXL_AVAILABLE = False

from .models import Pemilih
from apps.wilayah.models import TPS


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_admin:
            messages.error(request, 'Akses ditolak.')
            return redirect('/')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
@admin_required
def pemilih_list(request):
    tps_filter = request.GET.get('tps')
    pemilih_qs = Pemilih.objects.select_related('tps').all()
    if tps_filter:
        pemilih_qs = pemilih_qs.filter(tps_id=tps_filter)
    tps_list = TPS.objects.all()
    return render(request, 'pemilih/pemilih_list.html', {
        'pemilih_list': pemilih_qs,
        'tps_list': tps_list,
        'tps_filter': tps_filter,
    })


@login_required
@admin_required
def pemilih_import(request):
    if request.method == 'POST':
        uploaded_file = request.FILES.get('file')
        if not uploaded_file:
            messages.error(request, 'Pilih file terlebih dahulu.')
            return redirect('pemilih:pemilih_import')

        filename = uploaded_file.name.lower()
        created = 0
        errors = []

        try:
            if filename.endswith('.csv'):
                decoded = uploaded_file.read().decode('utf-8-sig')
                reader = csv.DictReader(io.StringIO(decoded))
                rows = list(reader)
            elif filename.endswith(('.xlsx', '.xls')) and OPENPYXL_AVAILABLE:
                wb = openpyxl.load_workbook(uploaded_file)
                ws = wb.active
                headers = [str(cell.value).strip() for cell in ws[1]]
                rows = []
                for row in ws.iter_rows(min_row=2, values_only=True):
                    rows.append(dict(zip(headers, row)))
            else:
                messages.error(request, 'Format file tidak didukung. Gunakan CSV atau XLSX.')
                return redirect('pemilih:pemilih_import')

            for i, row in enumerate(rows, start=2):
                try:
                    nik = str(row.get('NIK', '') or '').strip()
                    nama = str(row.get('Nama', '') or '').strip()
                    nomor_tps = str(row.get('Nomor TPS', '') or '').strip()
                    hak_wilayah = str(row.get('Hak Pilih Wilayah', '1')).strip() == '1'
                    hak_perempuan = str(row.get('Hak Pilih Perempuan', '0')).strip() == '1'

                    if not nik or not nama or not nomor_tps:
                        errors.append(f'Baris {i}: Data tidak lengkap.')
                        continue

                    tps = TPS.objects.filter(nomor=nomor_tps).first()
                    if not tps:
                        errors.append(f'Baris {i}: TPS {nomor_tps} tidak ditemukan.')
                        continue

                    _, created_flag = Pemilih.objects.update_or_create(
                        nik=nik,
                        defaults={
                            'nama': nama,
                            'tps': tps,
                            'hak_pilih_wilayah': hak_wilayah,
                            'hak_pilih_perempuan': hak_perempuan,
                        }
                    )
                    if created_flag:
                        created += 1
                except Exception as e:
                    errors.append(f'Baris {i}: {e}')

            messages.success(request, f'{created} data pemilih berhasil diimpor.')
            if errors:
                for err in errors[:10]:
                    messages.warning(request, err)
        except Exception as e:
            messages.error(request, f'Gagal membaca file: {e}')

        return redirect('pemilih:pemilih_list')

    return render(request, 'pemilih/pemilih_import.html')
