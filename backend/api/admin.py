from django.contrib import admin
from .models import (Plataforma, Juego, Equipo, Consola,
                      ControlUnidad, SesionEntrenamiento, Trofeo,
                      Usuario)


admin.site.register(Plataforma)
admin.site.register(Juego)
admin.site.register(Equipo)
admin.site.register(Consola)
admin.site.register(ControlUnidad)
admin.site.register(SesionEntrenamiento)
admin.site.register(Trofeo)
admin.site.register(Usuario)

# Register your models here.
