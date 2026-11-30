from django.db import migrations, models
import django.core.validators
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Hudebnik",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("jmeno", models.CharField(max_length=150, verbose_name="Jméno / název kapely")),
                ("zanr", models.CharField(max_length=80, verbose_name="Žánr")),
                ("rok_zalozeni", models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)], verbose_name="Rok založení")),
                ("popis", models.TextField(blank=True, verbose_name="Popis")),
            ],
            options={"verbose_name": "hudebník", "verbose_name_plural": "hudebníci", "ordering": ["jmeno"]},
        ),
        migrations.CreateModel(
            name="Pisen",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nazev", models.CharField(max_length=150, verbose_name="Název písně")),
                ("delka", models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)], verbose_name="Délka (sekundy)")),
                ("rok_vydani", models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)], verbose_name="Rok vydání")),
                ("hudebnik", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="pisne", to="katalog.hudebnik", verbose_name="Hudebník")),
            ],
            options={"verbose_name": "píseň", "verbose_name_plural": "písně", "ordering": ["nazev"]},
        ),
    ]
