from django.contrib import admin
from .models import Siswa, Absensi

class SiswaAdmin(admin.ModelAdmin):
    list_display = ('nama', 'jabatan', 'shift', 'barcode')
    search_fields = ('nama', 'jabatan', 'shift')
    list_filter = ('shift', 'jabatan')


class AbsensiAdmin(admin.ModelAdmin):
    list_display = ('siswa', 'tanggal', 'jenis_absen', 'status', 'terlambat', 'bukti_surat')
    list_filter = ('status', 'jenis_absen', 'terlambat', 'tanggal')
    search_fields = ('siswa__nama', 'siswa__jabatan', 'status')


admin.site.register(Siswa, SiswaAdmin)
admin.site.register(Absensi, AbsensiAdmin)
