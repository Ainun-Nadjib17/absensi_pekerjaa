from django.db import models
import os
import qrcode

def generate_barcode(instance):
    filename = f"{instance.nama.replace(' ', '_')}.png"
    filepath = os.path.join("barcode", filename)

    # barcode data: id | jabatan
    data = f"{instance.id}|{instance.jabatan}"
    full_path = os.path.join("media", filepath)

    img = qrcode.make(data)
    img.save(full_path)

    return filepath


class Siswa(models.Model):
    nama = models.CharField(max_length=200)
    jabatan = models.CharField(max_length=100, unique=True)   # nis → jabatan
    shift = models.CharField(max_length=50)                   # kelas → shift
    barcode = models.ImageField(upload_to='barcode/', null=True, blank=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        new_path = generate_barcode(self)
        if self.barcode != new_path:
            self.barcode = new_path
            super().save(update_fields=["barcode"])

    def __str__(self):
        return f"{self.nama} ({self.shift})"


class Absensi(models.Model):
    siswa = models.ForeignKey(Siswa, on_delete=models.CASCADE)
    tanggal = models.DateTimeField(auto_now_add=True)

    status = models.CharField(max_length=50)
    bukti_surat = models.ImageField(upload_to='bukti/', null=True, blank=True)

    jenis_absen = models.CharField(
        max_length=20,
        choices=[('Masuk', 'Masuk'), ('Pulang', 'Pulang')],
        default='Masuk'
    )
    terlambat = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.siswa.nama} - {self.tanggal}"
