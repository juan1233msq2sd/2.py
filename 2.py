#Paso 1. mostrar mensaje de bienvenida

print("=" * 60)

print("BIENVENIDO A ECORIDE MOVILIDAD SOSTENIBLE")
print("=" * 60)
print()

print("\n" + "=" * 60)
print("MENÚ PRINCIPAL")
print("=" * 60)
print("1. Alquilar Bicicleta")
print("2. Consultar Tarifas")
print("3. Información Descuentos")
print("4. Salir Del Sistema")
print("=" * 60)

while True:

    opcion_menu = int(input("seleccione una opcion(1-4):"))

    if opcion_menu == 1:    
    # Proceso Alquiler Bicicleta
        print("\n" + "-" * 60)  
        print("ESCOJA EL TIPO DE BICICLETA")
        opcion_bicicleta = int(input("seleccione 1. premium 2. estandar"))
        
        print("-" * 60)
