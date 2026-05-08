libras = float(input("Cuántas libras de chicharrón compraste? "))
costo_libra = float(input("Cuánto costó la libra? "))
cantidad = float(input("Cuántas pupusas salen de esa compra en total? "))
precio_venta = float(input("A qué precio vendes cada puspusa? "))

costo_total = libras*costo_libra
costo_unitario = costo_total/cantidad
ganancia = precio_venta - costo_unitario    
margen_porcentaje = (ganancia/precio_venta)*100

if margen_porcentaje < 30:
    print("ALERTA: Tu ganancia es muy baja")
    print("Consejo: Sube el precio o busca chicharrón más barato")
elif margen_porcentaje >= 30 and margen_porcentaje < 50:
    print("ESTADO: Saludable.")
    print("Es un buen negocio, pero mantén controlados los gastos.")
else:
    print("EXCELENTE: Margen superior al 50%")
    print("¡Este producto es una mina de oro! ")


print(f"---------------------------------------------------------------")
print(f"Invertiste: Q{costo_total}")
print(f"Cada pupusa tiene un costo de chicharrón de: Q{costo_unitario}")
print(f"Tu margen de ganancia es del: {margen_porcentaje}%")
