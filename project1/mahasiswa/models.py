from django.db import models

class Mahasiswa(models.Model):
    nama = models.CharField(max_length=100)
    npm = models.CharField(max_length=20)
    email = models.EmailField()
    nohp = models.CharField(max_length=20, default='')
    jurusan = models.CharField(max_length=100, default='')

    class Meta:
        verbose_name = "Mahasiswa"
        verbose_name_plural = "Mahasiswas"

    def __str__(self):
        return f"{self.nama} ({self.npm})"
