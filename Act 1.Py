import random

def cafeteria_simulacion():
    productos = ["Capuchino", "Frappé", "Café con leche", "Pastel"]

    print("=== Simulación de 10 minutos en la cafetería ===\n")

    for minuto in range(1, 11):  # del 1 al 10
        cliente_llega = random.choice([True, False])  # 50% de probabilidad

        if cliente_llega:
            num_clientes = random.randint(1, 3)  # entre 1 y 3 clientes
            print(f"Minuto {minuto}: Llegan {num_clientes} cliente(s).")

            for i in range(1, num_clientes + 1):
                pedido = random.choice(productos)
                tiempo_espera = random.randint(1, 5)  # entre 1 y 5 minutos
                print(f"  Cliente {i} pide: {pedido}. Tiempo de espera: {tiempo_espera} min.")
        else:
            print(f"Minuto {minuto}: No llega ningún cliente.")

    print("\n=== Fin de la simulación ===")

# Ejecutar la simulación
if __name__ == "__main__":
    cafeteria_simulacion()
