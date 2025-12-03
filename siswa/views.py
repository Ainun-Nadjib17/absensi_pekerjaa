from django.shortcuts import render, redirect, get_object_or_404
from .forms import SiswaForm
from .models import Siswa, Absensi

import qrcode
from io import BytesIO
from django.core.files.base import ContentFile

from datetime import datetime, time


def registrasi(request):
    if request.method == "POST":
        form = SiswaForm(request.POST)
        if form.is_valid():
            siswa = form.save()

            # QR data: id | jabatan
            qr_data = f"{siswa.id}|{siswa.jabatan}"
            qr_img = qrcode.make(qr_data)

            buffer = BytesIO()
            qr_img.save(buffer, format="PNG")

            filename = f"{siswa.nama.replace(' ', '_')}.png"

            siswa.barcode.save(
                filename,
                ContentFile(buffer.getvalue()),
                save=True
            )

            return render(request, 'barcode.html', {'siswa': siswa})

    else:
        form = SiswaForm()

    return render(request, 'registrasi.html', {'form': form})


def scan(request):
    return render(request, "scan.html")


def absen(request, data):
    try:
        id_siswa, jabatan = data.split("|")
    except ValueError:
        return render(request, "error.html", {"msg": "QR Code tidak valid"})

    siswa = get_object_or_404(Siswa, id=id_siswa, jabatan=jabatan)

    if request.method == "POST":
        status = request.POST.get("status")
        bukti = request.FILES.get("bukti")
        jenis_absen = request.POST.get("jenis_absen")

        now = datetime.now().time()
        telat = False

        # Logika telat
        if jenis_absen == "Masuk":
            batas = time(8, 0)
            if now > batas:
                telat = True

        elif jenis_absen == "Pulang":
            batas = time(16, 0)
            if now < batas:
                telat = True

        Absensi.objects.create(
            siswa=siswa,
            status=status,
            bukti_surat=bukti,
            jenis_absen=jenis_absen,
            terlambat=telat
        )

        return render(request, "success.html", {"siswa": siswa})

    return render(request, "absen_form.html", {"siswa": siswa})


def dashboard(request):
    return render(request, "dashboard.html")


def about(request):
    return render(request, "about.html")
