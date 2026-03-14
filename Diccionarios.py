# Ejercicio: 28. Crea un diccionario que almacene productos con su precio. Luego pide al usuario un
# producto y muestra su precio o un mensaje si no existe.

productos = {"Producto1":{"Nombre":"Mouse","Precio":"$20"}, 
            "Producto2":{"Nombre":"Teclado","Precio":"$15.50"},
            "Producto3":{"Nombre":"Monitor","Precio":"$250.50"},
            "Producto4":{"Nombre":"Mousepad","Precio":"$18.80"}
            }

busqueda = input("Ingrese el nombre de un producto:")

# for i in range(len(productos)):
#     producto = productos[f"Producto{i+1}"]
#     if(producto["Nombre"].lower() == busqueda.lower()):
#         print(f'El precio de {producto["Nombre"]} es {producto["Precio"]}.')
#         break
# else:
#     print("No se encontró el producto.")

# Ideal solution
for clave,valor in productos.items():
    if valor.get("Nombre").lower() == busqueda.lower():
        print(f'El precio de {valor.get("Nombre")} es {valor.get("Precio")}.')
        break 
else:
    print("No se encontró el producto.")