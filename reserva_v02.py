# Proyecto P01 · Sistema de reservas sencillo
# v0.2: recibimos una solicitud y calculamos una estimación didáctica

persona = input("Nombre o alias: ")
actividad = input("¿Qué actividad desea reservar?: ")
fecha = input("¿Qué fecha propone?: ")
plazas_txt = input("¿Cuántas plazas solicita?: ")

plazas = int(plazas_txt)
tarifa_demo = 12.50  # valor ficticio acordado para la práctica
total_estimado = plazas * tarifa_demo

print("\n--- Solicitud recibida ---")
print("Persona:", persona)
print("Actividad:", actividad)
print("Fecha propuesta:", fecha)
print("Plazas solicitadas:", plazas)
print("Tarifa de demostración:", tarifa_demo)
print("Total estimado:", total_estimado)