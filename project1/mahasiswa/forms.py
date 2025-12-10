from django import forms

class MahasiswaForm(forms.Form):
    nama = forms.CharField(label='Nama', max_length=100)
    npm = forms.CharField(label='NPM', max_length=20)
    email = forms.EmailField(label='Email')
    nohp = forms.CharField(label='No. HP', max_length=20)
    jurusan = forms.CharField(label='Jurusan', max_length=100)
    nohp = forms.CharField(label='No. HP', max_length=20)
    jurusan = forms.CharField(label='Jurusan', max_length=100)
