from django.core.validators import MinValueValidator
from django.db import models


class Hudebnik(models.Model):
    jmeno = models.CharField("Jméno / název kapely", max_length=150)
    zanr = models.CharField("Žánr", max_length=80)
    rok_zalozeni = models.PositiveIntegerField("Rok založení", validators=[MinValueValidator(1)])
    popis = models.TextField("Popis", blank=True)

    class Meta:
        ordering = ["jmeno"]
        verbose_name = "hudebník"
        verbose_name_plural = "hudebníci"

    def __str__(self):
        return self.jmeno


class Pisen(models.Model):
    nazev = models.CharField("Název písně", max_length=150)
    delka = models.PositiveIntegerField("Délka (sekundy)", validators=[MinValueValidator(1)])
    rok_vydani = models.PositiveIntegerField("Rok vydání", validators=[MinValueValidator(1)])
    hudebnik = models.ForeignKey(
        Hudebnik,
        on_delete=models.CASCADE,
        related_name="pisne",
        verbose_name="Hudebník",
    )

    class Meta:
        ordering = ["nazev"]
        verbose_name = "píseň"
        verbose_name_plural = "písně"

    def __str__(self):
        return self.nazev

    def delka_mmss_k7(self):
        minuty, sekundy = divmod(self.delka, 60)
        return f"{minuty}:{sekundy:02d}"
