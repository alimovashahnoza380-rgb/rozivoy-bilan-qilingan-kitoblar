from django.shortcuts import render, get_object_or_404
# Agar ilova (app) nomi 'kiyoblar' bo'lsa, quyidagini 'kiyoblar.models' qiling
from kitoblar.models import Kitob 

def kitoblar_royxati(request):
    kitoblar = Kitob.objects.all()
    ctx = {'kitoblar': kitoblar}
    # Muammo shu yerda edi: context (ctx) argumenti berildi
    return render(request, 'royxat.html', ctx) 

def kitob_batafsil(request, pk):
    # Safe coding: Agar kitob topilmasa, xatolik o'rniga 404 sahifasi qaytadi
    kitob = get_object_or_404(Kitob, pk=pk)
    return render(request, 'batafsil.html', {'kitob': kitob})