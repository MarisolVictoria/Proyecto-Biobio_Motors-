from taller.models import Cliente, Vehiculo, Servicio, OrdenReparacion
from datetime import date

# Crear clientes
c1 = Cliente.objects.create(nombre="Juan", apellido="Pérez", telefono="123456789", email="juan@example.com")
c2 = Cliente.objects.create(nombre="María", apellido="López", telefono="987654321")

# Crear vehículos
v1 = Vehiculo.objects.create(patente="AA1111", marca="Toyota", modelo="Corolla", anio=2018, cliente=c1)
v2 = Vehiculo.objects.create(patente="BB2222", marca="Hyundai", modelo="i10", anio=2020, cliente=c2)

# Crear servicios
s1 = Servicio.objects.create(nombre="Cambio de aceite", precio=25000)
s2 = Servicio.objects.create(nombre="Alineación", precio=15000)
s3 = Servicio.objects.create(nombre="Frenos", precio=40000)

# Crear órdenes de reparación
o1 = OrdenReparacion.objects.create(
    vehiculo=v1,
    fecha_ingreso=date(2025, 9, 1),
    estado="en_progreso",
    monto_total=25000
)
o1.servicios.add(s1)

o2 = OrdenReparacion.objects.create(
    vehiculo=v2,
    fecha_ingreso=date(2025, 9, 5),
    estado="ingresado",
    monto_total=55000
)
o2.servicios.add(s2, s3)
