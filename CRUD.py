#1 - create
#1.1/1.2 - definir arreglos de información
#store = ["Adidas"]
#size = ["M"]
#price = [250.00]
#color = ["Blanco"]
#style = ["Oversize"]
#unificación en estructura de datos

products = [
    {"store": "Adidas",
     "size" : "M",
     "Price" : 250.00,
     "color" : "Blanco",
     "style" : "Oversze"
     }
]

#1.3 - ESTABLECIMIENTO DEL LIMITE DE REGISTROS
limit_regs = int(input("Cuantas cuentas quiere agregar?: "))
for cicle in range(limit_regs):
    print(f" \n---Ingreso de prenda #{cicle+1}---")
    #ingreso de datos
    new_store= input("Ingrese nueva prenda: ")
    new_size = input("Ingrese tamaño de la prenda: ")
    new_price = float(input("Imgresa el precio de la prenda: "))
    new_color = input("Ingrese el color de la prenda: ")
    new_style = input("Ingrese estilo de la prenda: ")

#1.4 VALIDACIÓN DE DATOS (INGRESOS)
    if (new_price < 125 or new_price > 350):
        print("Precio de articulo no aplica...")
    else:
        products.append({
            "store" : new_store,
            "size" : new_size,
            "price" : new_price,
            "color" : new_color,
            "style" : new_style
            })
        print("Datos guardados exitosamente...")

#READ MUESTRA DE DATOS

print("\nLISTA DE JUEGOS: \n")
for reg_position in products:
    position = products.index(reg_position)
    print("\nPosición de Registro: ", position)
    print("\nNombre de la prenda: ", reg_position["store"])
    print("\nTamaño de la prenda: ", reg_position["size"])
    print("\nColor de la prenda: ", reg_position["color"])
    print("\nEstilo de la prenda: ", reg_position["style"])
    print("\n")

print(products)

print("Busqueda de registros:")
search_name = input("Ingrese nombre de la prenda: ")
flag = False
for lenght_products in range(len(products)):
    if products[lenght_products]["store"] == search_name:
        print("Nombre encontrado - mostrando resultados...")
        flag = True
        print(products[lenght_products])
if flag == False:
    print("Nombre no encontrado")

print("\nActualización de datos\n")
update_name = input("Ingrese el nombre de la marca de prenda a actualizar: ")
flag_update = False
for position in range(len(products)):
    if products[position]["store"] == update_name:
        flag_update = True
        print("Registro encontrado....")
        replace_store = input("Ingrese el nombre de la marca de prenda a reemplazar: ")
        replace_size = input("Ingrese el tamaño de la prenda a reemplazar: ")
        replace_price = input("Ingrese el precio de la prenda a reemplazar: ")
        replace_color = input("Ingrese el color de la prenda a reemplazar: ")
        replace_style = input("Ingrese sestilo de la prenda a reemplazar: ")

        products[position]["store"] = replace_store
        products[position]["size"] = replace_size
        products[position]["price"] = replace_price
        products[position]["color"] = replace_color
        products[position]["style"] = replace_style
        print("Registro de datos actualizado correctamente")

if flag_update == False:
    print("Nombre no encontrado")

print("\nEliminación de registros logicamente\n")
delete_store = input("Ingrese el nombre de la marca a eliminar: ")
delete_flag = False
for position in range(len(products)):
    if products[position]["store"] == delete_store:
        delete_flag = True
        print("Registro encontrado....")

        products[position]["activ"] = False
        print("Registro eliminado correctamente...")
if delete_flag == False:
    print("Registro no se encuentra")

print("\nLista de datos\n")
for reg_position in products:
    print("\nPosicion de Reegistro: ", reg_position)

