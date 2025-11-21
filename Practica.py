libras = float(input("Cuántas libras de chicharrón compraste? "))
costo_libra = float(input("Cuánto costó la libra? "))
cantidad = float(input("Cuántas pupusas salen de esa compra? "))
precio_venta = float(input("A qué precio vendes cada puspusa? "))

costo_total = libras*costo_libra
costo_unitario = costo_total/cantidad
ganancia = precio_venta - costo_unitario    
margen_porcentaje = (ganancia/precio_venta)*100


print(f"----------------------------------------------")
print(f"Invertiste: Q{costo_total}")
print(f"Cada pupusa tiene un costo de chicharrón de: Q{costo_unitario}")
print(f"Tu margen de ganancia es del: Q{margen_porcentaje}%")
