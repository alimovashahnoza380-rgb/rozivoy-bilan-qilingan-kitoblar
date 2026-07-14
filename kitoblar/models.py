from django.db import models

class Kitob(models.Model):
    nomi = models.CharField(max_length=200)
    muallifi = models.CharField(max_length=150)
    chop_etilgan_yili = models.IntegerField()
    sahifalar_soni = models.IntegerField()

 

    def __str__(self):
        return f"{self.nomi}"
    