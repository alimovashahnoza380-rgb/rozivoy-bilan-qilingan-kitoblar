from django.shortcuts import render
from kitoblar.models import Kitob

def kitoblar_royxati(request):
    kitoblar = Kitob.objects.all()
    ctx = {'kitoblar': kitoblar}
    return render(request, 'royxat.html', )

def kitob_batafsil(request, pk):
    kitob = Kitob.objects.get(pk=pk)
    return render(request, 'batafsil.html', {'kitob': kitob})