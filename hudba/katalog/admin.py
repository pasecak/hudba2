from django.contrib import admin
from .models import Hudebnik, Pisen


class PisenInline(admin.TabularInline):
    model = Pisen
    extra = 1


@admin.register(Hudebnik)
class HudebnikAdmin(admin.ModelAdmin):
    list_display = ("jmeno", "zanr", "rok_zalozeni")
    search_fields = ("jmeno", "zanr")
    inlines = [PisenInline]


@admin.register(Pisen)
class PisenAdmin(admin.ModelAdmin):
    list_display = ("nazev", "hudebnik", "delka", "rok_vydani")
    list_filter = ("rok_vydani",)
    search_fields = ("nazev", "hudebnik__jmeno")
