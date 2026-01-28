import time
import random
import os

# --- ARTE ASCII ---
ARTE_GATO_BIENVENIDA = r"""
      /\_/\
     ( o.o )
     > ^ <
    /  |  \
   /   |   \
  /    |    \
 |-----|-----|
 | Michi Pan |
 |___________|
"""

ARTE_DONA = r"""
      .--.
     /,-. G
    ( o o)
     `~-'
"""

ARTE_GATO_DURMIENDO = r"""
       |\      _,,,---,,_
 Zzz  /,`.-'`'    -.  ;-;;,_
      |,4-  ) )-,_..;\ (  `'-'
     '---''(_/--'  `-'\_)
"""

# --- CONFIGURACIÓN INICIAL DEL JUEGO ---

# Diccionario de donas temáticas: {id: {nombre, costo, precio}}
DONAS = {
    "1": {"nombre": "Glaseado 'El Caza'", "costo": 2.50, "precio": 5.00},
    "2": {"nombre": "Berlina 'Bombardero'", "costo": 3.00, "precio": 6.00},
    "3": {"nombre": "Relleno 'Zeppelin'", "costo": 3.50, "precio": 7.00},
    "4": {"nombre": "Aro 'El Jet'", "costo": 4.00, "precio": 8.00},
}

# Estado inicial del juego
estado_juego = {
    "dia": 1,
    "capital": 100.00,
    "inventario": {id_dona: 0 for id_dona in DONAS},
    "costos_diarios": 0.0,
    "ventas_diarias": 0.0,
}

# --- FUNCIONES DEL JUEGO ---

def limpiar_pantalla():
    """Limpia la pantalla de la consola."""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_transicion(arte, mensaje, duracion=2):
    """Muestra una transición con arte ASCII."""
    limpiar_pantalla()
    print(arte)
    print(f"\n{mensaje}")
    time.sleep(duracion)

def imprimir_encabezado(mensaje):
    """Imprime un encabezado vistoso para cada sección."""
    limpiar_pantalla()
    print("=" * 50)
    print(f"--- Michi Pan --- Día: {estado_juego['dia']} ---")
    print(f"--- Capital: ${estado_juego['capital']:.2f} ---")
    print("=" * 50)
    print(f"\n>> {mensaje}\n")

def fase_produccion():
    """El jugador decide qué y cuántas donas hornear."""
    imprimir_encabezado("Fase de Producción (Mañana)")
    estado_juego["costos_diarios"] = 0.0

    print("Inventario actual, miau:")
    for id_dona, cantidad in estado_juego["inventario"].items():
        print(f"- {DONAS[id_dona]['nombre']}: {cantidad} unidades")
    print("-" * 20)

    while True:
        print("\n¿Qué delicia quieres hornear?")
        for id_dona, dona in DONAS.items():
            print(f"  [{id_dona}] {dona['nombre']} (Costo: ${dona['costo']:.2f})")
        print("  [0] Terminar producción y amasar... digo, empezar el día")

        eleccion = input("\nElige una opción: ")

        if eleccion == "0":
            break

        if eleccion in DONAS:
            costo_dona = DONAS[eleccion]['costo']
            while True:
                try:
                    cantidad_str = input(f"¿Cuántas unidades de '{DONAS[eleccion]['nombre']}' quieres hornear? ")
                    if not cantidad_str: continue
                    cantidad = int(cantidad_str)
                    if cantidad < 0:
                        print("¡Miau! No puedes hornear una cantidad negativa.")
                        continue
                    break
                except ValueError:
                    print("Por favor, introduce un número válido, miau.")
            
            costo_total = cantidad * costo_dona
            if estado_juego["capital"] >= costo_total:
                estado_juego["capital"] -= costo_total
                estado_juego["costos_diarios"] += costo_total
                estado_juego["inventario"][eleccion] += cantidad
                print(f"\n¡Purrfecto! Has horneado {cantidad} '{DONAS[eleccion]['nombre']}'.")
                print(f"Costo de producción: ${costo_total:.2f}. Capital restante: ${estado_juego['capital']:.2f}")
            else:
                print("\n¡Oh no! No tienes suficiente capital para hornear tanto, miau.")
            
            input("\nPulsa Enter para continuar...")
            imprimir_encabezado("Fase de Producción (Mañana)")
        else:
            print("Opción no válida. Inténtalo de nuevo, miau.")

def fase_produccion_rapida():
    """Ofrece una oportunidad de producción rápida a mitad del día."""
    imprimir_encabezado("Oportunidad de Producción Rápida")
    print("Has atendido a 3 clientes. Tienes un momento para reabastecer el inventario, ¡miau!")
    
    while True:
        decision = input("¿Deseas hacer una producción rápida? (s/n): ").lower()
        if decision in ['s', 'n']:
            break
        print("Opción no válida. Introduce 's' para sí o 'n' para no.")
        
    if decision == 's':
        print("\nElige una dona para hornear rápidamente.")
        for id_dona, dona in DONAS.items():
            print(f"  [{id_dona}] {dona['nombre']} (Costo: ${dona['costo']:.2f})")
        
        eleccion = input("\nElige una opción: ")

        if eleccion in DONAS:
            costo_dona = DONAS[eleccion]['costo']
            while True:
                try:
                    cantidad_str = input(f"¿Cuántas unidades de '{DONAS[eleccion]['nombre']}' quieres hornear? ")
                    if not cantidad_str: continue
                    cantidad = int(cantidad_str)
                    if cantidad < 0:
                        print("¡Miau! No puedes hornear una cantidad negativa.")
                        continue
                    break
                except ValueError:
                    print("Por favor, introduce un número válido.")
            
            costo_total = cantidad * costo_dona
            if estado_juego["capital"] >= costo_total:
                estado_juego["capital"] -= costo_total
                estado_juego["costos_diarios"] += costo_total
                estado_juego["inventario"][eleccion] += cantidad
                print(f"\n¡Purrfecto! Has horneado {cantidad} '{DONAS[eleccion]['nombre']}'.")
            else:
                print("\n¡Oh no! No tienes suficiente capital para hornear eso.")
        else:
            print("Opción no válida. La oportunidad se esfuma... como un ratón.")
    else:
        print("Decides no producir. El día continúa, miau.")
        
    input("\nPulsa Enter para continuar con las ventas...")


def fase_ventas():
    """Simula la llegada de clientes y las ventas."""
    imprimir_encabezado("Fase de Ventas (Día)")
    num_clientes = random.randint(3, 7)
    print(f"Hoy te visitarán {num_clientes} clientes. ¡A vender, miau!\n")
    time.sleep(2)

    for i in range(num_clientes):
        imprimir_encabezado(f"Cliente {i + 1} de {num_clientes}")
        
        id_dona_pedida = random.choice(list(DONAS.keys()))
        cantidad_pedida = random.randint(1, 5)
        dona_pedida = DONAS[id_dona_pedida]

        print(f"Un cliente entra. Dice: '¡Miau! Quisiera {cantidad_pedida} de '{dona_pedida['nombre']}'.'")
        
        print("\nTu inventario felino:")
        for id_dona, cantidad in estado_juego["inventario"].items():
            print(f"- {DONAS[id_dona]['nombre']}: {cantidad} unidades")

        if estado_juego["inventario"][id_dona_pedida] >= cantidad_pedida:
            ingreso = cantidad_pedida * dona_pedida["precio"]
            estado_juego["inventario"][id_dona_pedida] -= cantidad_pedida
            estado_juego["capital"] += ingreso
            estado_juego["ventas_diarias"] += ingreso
            print(f"\n¡Venta purrfecta! Has ganado ${ingreso:.2f}.")
        else:
            print(f"\n¡Miau! No tienes suficientes '{dona_pedida['nombre']}'. Un cliente se va triste.")

        if (i + 1) % 3 == 0 and (i + 1) < num_clientes:
            input("\nPulsa Enter para continuar...")
            fase_produccion_rapida()
        else:
            input("\nPulsa Enter para atender al siguiente cliente...")

def calcular_y_aplicar_impuestos(ganancia_bruta):
    """Calcula y aplica los impuestos basados en el régimen mexicano simplificado."""
    print("\n--- Cálculo de Impuestos (Régimen Simplificado de Confianza) ---")
    
    iva_ventas = estado_juego["ventas_diarias"] * 0.16
    iva_costos = estado_juego["costos_diarios"] * 0.16
    iva_a_pagar = max(0, iva_ventas - iva_costos)
    
    print(f"IVA por ventas (16%):           ${iva_ventas:.2f}")
    print(f"IVA acreditable por costos (16%): - ${iva_costos:.2f}")
    print(f"Total de IVA a pagar:             ${iva_a_pagar:.2f}")
    
    isr_a_pagar = 0
    if ganancia_bruta > 0:
        isr_a_pagar = ganancia_bruta * 0.01
    
    print(f"ISR sobre ganancia (1%):        ${isr_a_pagar:.2f}")
    
    total_impuestos = iva_a_pagar + isr_a_pagar
    print("-" * 35)
    print(f"Total de impuestos a deducir:   ${total_impuestos:.2f}")
    
    estado_juego["capital"] -= total_impuestos
    
    print(f"\nCapital tras impuestos: ${estado_juego['capital']:.2f}")
    return total_impuestos

def fase_contabilidad():
    """Muestra el resumen financiero del día y calcula impuestos."""
    imprimir_encabezado("Fase de Contabilidad (Noche)")
    
    ganancia_bruta = estado_juego["ventas_diarias"] - estado_juego["costos_diarios"]
    
    print("--- Resumen del Día ---")
    print(f"Ventas totales:   ${estado_juego['ventas_diarias']:.2f}")
    print(f"Costos totales: - ${estado_juego['costos_diarios']:.2f}")
    print("-" * 25)
    
    if ganancia_bruta >= 0:
        print(f"Ganancia bruta:   ${ganancia_bruta:.2f}")
    else:
        print(f"Pérdida bruta:    -${abs(ganancia_bruta):.2f}")
        
    impuestos_pagados = calcular_y_aplicar_impuestos(ganancia_bruta)
    ganancia_neta = ganancia_bruta - impuestos_pagados
    
    print("\n--- Resultado Final del Día ---")
    if ganancia_neta >= 0:
        print(f"Ganancia NETA (después de impuestos): ${ganancia_neta:.2f}")
    else:
        print(f"Pérdida NETA (después de impuestos):  -${abs(ganancia_neta):.2f}")
        
    print(f"\nCapital final: ${estado_juego['capital']:.2f}")
    
    if estado_juego["capital"] < 20:
        print("\nADVERTENCIA: Tu capital es muy bajo. El negocio está en riesgo, miau.")
        if estado_juego['capital'] <=0:
             print("¡Has quebrado! El sueño de 'Michi Pan' ha terminado.")
             return False

    input("\nPulsa Enter para pasar al siguiente día...")
    return True


def juego():
    """Bucle principal del juego."""
    limpiar_pantalla()
    print(ARTE_GATO_BIENVENIDA)
    print("¡Bienvenido a la panadería 'Michi Pan'!")
    print("\nTu misión es vender donas con temática de aviones")
    print("y convertir este pequeño local en un imperio felino. ¡Miau!")
    input("\nPulsa Enter para empezar tu primer día...")
    
    while True:
        fase_produccion()
        
        mostrar_transicion(ARTE_DONA, "¡La producción está lista! ¡A vender!", duracion=3)
        
        fase_ventas()
        
        mostrar_transicion(ARTE_GATO_DURMIENDO, "El día termina. A contar las ganancias y a descansar...", duracion=3)

        if not fase_contabilidad():
            break
            
        estado_juego["dia"] += 1

    print("\n--- FIN DEL JUEGO ---")
    print(f"Has sobrevivido {estado_juego['dia'] - 1} días.")
    print(f"Tu capital final es de ${estado_juego['capital']:.2f}.")
    print("¡Gracias por jugar en Michi Pan!")


if __name__ == "__main__":
    juego()
