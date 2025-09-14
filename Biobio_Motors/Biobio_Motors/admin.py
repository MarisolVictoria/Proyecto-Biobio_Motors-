from django.contrib import taller # pyright: ignore[reportMissingModuleSource]
from .models import Cliente, Vehiculo, Servicio, OrdenReparacion

taller.site.register(Cliente)
taller.site.register(Vehiculo)
taller.site.register(Servicio)
taller.site.register(OrdenReparacion)
