from django.contrib import admin
from .models import Siswa, Absensi

class SiswaAdmin(admin.ModelAdmin):
    list_display = ('nama', 'nis', 'kelas')
    search_fields = ('nama', 'nis', 'kelas')
    list_filter = ('kelas',)


class AbsensiAdmin(admin.ModelAdmin):
    list_display = ('siswa', 'tanggal', 'jenis_absen', 'status', 'terlambat', 'bukti_surat')
    list_filter = ('status', 'jenis_absen', 'terlambat', 'tanggal', 'siswa__kelas')
    search_fields = ('siswa__nama', 'siswa__nis', 'status')


admin.site.register(Siswa, SiswaAdmin)
admin.site.register(Absensi, AbsensiAdmin)
