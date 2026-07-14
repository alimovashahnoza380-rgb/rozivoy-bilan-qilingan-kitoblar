from django.urls import path
from kitoblar import views

urlpatterns = [
    # name='kitoblar_royxati' shablondagi havola bilan bir xil bo'lishi shart
    path('kitoblar/', views.kitoblar_royxati, name='kitoblar_royxati'),
    
    # <int:pk> views.py dagi 'pk' parametri bilan mos kelishi shart
    path('kitob/<int:pk>/', views.kitob_batafsil, name='kitob_batafsil'),
]