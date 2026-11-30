from django.contrib import messages
from django.db.models import Count, Sum
from django.shortcuts import get_object_or_404, redirect, render
from .forms import HudebnikForm, PisenForm
from .models import Hudebnik, Pisen


def hudebnik_seznam(request):
    hudebnici = Hudebnik.objects.annotate(pocet_pisni=Count("pisne"))
    hledat = request.GET.get("q", "").strip()
    zanr = request.GET.get("zanr", "").strip()
    if hledat:
        hudebnici = hudebnici.filter(jmeno__icontains=hledat)
    if zanr:
        hudebnici = hudebnici.filter(zanr__iexact=zanr)
    zanry = Hudebnik.objects.order_by("zanr").values_list("zanr", flat=True).distinct()
    return render(request, "katalog/hudebnik_seznam.html", {
        "hudebnici": hudebnici, "q": hledat, "vybrany_zanr": zanr, "zanry": zanry,
    })


def hudebnik_detail(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    soucet = hudebnik.pisne.aggregate(celkem=Sum("delka"))["celkem"] or 0
    return render(request, "katalog/hudebnik_detail.html", {
        "hudebnik": hudebnik, "celkova_delka": soucet,
    })


def hudebnik_novy(request):
    form = HudebnikForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        hudebnik = form.save()
        messages.success(request, "Hudebník byl úspěšně přidán.")
        return redirect("hudebnik_detail", pk=hudebnik.pk)
    return render(request, "katalog/hudebnik_form.html", {"form": form, "nadpis": "Přidat hudebníka"})


def hudebnik_upravit(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    form = HudebnikForm(request.POST or None, instance=hudebnik)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Údaje hudebníka byly upraveny.")
        return redirect("hudebnik_detail", pk=hudebnik.pk)
    return render(request, "katalog/hudebnik_form.html", {
        "form": form, "nadpis": "Upravit hudebníka", "hudebnik": hudebnik,
    })


def hudebnik_smazat(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    pocet = hudebnik.pisne.count()
    if request.method == "POST":
        hudebnik.delete()
        messages.success(request, "Hudebník i jeho písně byly smazány.")
        return redirect("hudebnik_seznam")
    return render(request, "katalog/hudebnik_smazat.html", {
        "hudebnik": hudebnik, "pocet_pisni": pocet,
    })


def pisen_nova(request, hudebnik_id):
    hudebnik = get_object_or_404(Hudebnik, pk=hudebnik_id)
    form = PisenForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        pisen = form.save(commit=False)
        pisen.hudebnik = hudebnik
        pisen.save()
        messages.success(request, "Píseň byla přidána.")
        return redirect("hudebnik_detail", pk=hudebnik.pk)
    return render(request, "katalog/pisen_form.html", {
        "form": form, "hudebnik": hudebnik, "nadpis": f"Nová píseň – {hudebnik.jmeno}",
    })


def pisen_upravit(request, hudebnik_id, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=hudebnik_id)
    pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
    form = PisenForm(request.POST or None, instance=pisen)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Píseň byla upravena.")
        return redirect("hudebnik_detail", pk=hudebnik.pk)
    return render(request, "katalog/pisen_form.html", {
        "form": form, "hudebnik": hudebnik, "nadpis": f"Upravit píseň – {pisen.nazev}",
    })


def pisen_smazat(request, hudebnik_id, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=hudebnik_id)
    pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
    if request.method == "POST":
        pisen.delete()
        messages.success(request, "Píseň byla smazána.")
        return redirect("hudebnik_detail", pk=hudebnik.pk)
    return render(request, "katalog/pisen_smazat.html", {
        "hudebnik": hudebnik, "pisen": pisen,
    })
