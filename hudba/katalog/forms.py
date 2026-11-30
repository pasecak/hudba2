from django import forms
from django.utils import timezone
from .models import Hudebnik, Pisen


class HudebnikForm(forms.ModelForm):
    class Meta:
        model = Hudebnik
        fields = ["jmeno", "zanr", "rok_zalozeni", "popis"]
        widgets = {
            "popis": forms.Textarea(attrs={"rows": 4}),
        }


class PisenForm(forms.ModelForm):
    class Meta:
        model = Pisen
        fields = ["nazev", "delka", "rok_vydani"]

    def clean_delka(self):
        delka = self.cleaned_data["delka"]
        if delka <= 0:
            raise forms.ValidationError("Délka musí být kladné číslo.")
        return delka

    def clean_rok_vydani(self):
        rok = self.cleaned_data["rok_vydani"]
        if rok > timezone.localdate().year:
            raise forms.ValidationError("Rok vydání nesmí být v budoucnosti.")
        return rok
