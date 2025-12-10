from django.shortcuts import render, get_object_or_404, redirect
from .forms import MahasiswaForm
from .models import Mahasiswa
from django.contrib.auth.decorators import login_required
@login_required
def input_mahasiswa(request):
    pesan = ""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            Mahasiswa.objects.create(
                nama=form.cleaned_data['nama'],
                npm=form.cleaned_data['npm'],
                email=form.cleaned_data['email'],
                nohp=form.cleaned_data['nohp'],
                jurusan=form.cleaned_data['jurusan']
            )
            pesan = "Data berhasil tersimpan"
            form = MahasiswaForm()
    else:
        form = MahasiswaForm()

    semua_mahasiswa = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/input.html', {'form': form, 'pesan': pesan, 'semua_mahasiswa': semua_mahasiswa})


@login_required
def edit_mahasiswa(request, pk):
    """Edit data mahasiswa dengan primary key `pk`.

    GET: tampilkan form dengan data yang sudah ada.
    POST: simpan perubahan dan redirect ke halaman input.
    """
    mhs = get_object_or_404(Mahasiswa, pk=pk)
    
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            mhs.nama = form.cleaned_data['nama']
            mhs.npm = form.cleaned_data['npm']
            mhs.email = form.cleaned_data['email']
            mhs.nohp = form.cleaned_data['nohp']
            mhs.jurusan = form.cleaned_data['jurusan']
            mhs.save()
            return redirect('input_mahasiswa')
    else:
        form = MahasiswaForm(initial={
            'nama': mhs.nama,
            'npm': mhs.npm,
            'email': mhs.email,
            'nohp': mhs.nohp,
            'jurusan': mhs.jurusan,
        })
    
    return render(request, 'mahasiswa/edit.html', {'form': form, 'mhs': mhs})

@login_required
def delete_mahasiswa(request, pk):
    """Hapus mahasiswa dengan primary key `pk`.

    Hanya menerima POST untuk melakukan penghapusan lalu redirect ke halaman input.
    """
    if request.method == 'POST':
        mhs = get_object_or_404(Mahasiswa, pk=pk)
        mhs.delete()
    return redirect('input_mahasiswa')
