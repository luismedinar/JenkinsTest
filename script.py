import numpy as np
import matplotlib.pyplot as plt
import csv

def resolver_sistema():
  print("Resolviendo un sistema de ecuaciones lineales...")

  # Definir una matriz de coeficientes y un vector de términos independientes
  A = np.array([[3, 1, -1], [2, 4, 1], [-1, 2, 5]])
  b = np.array([[4], [1], [1]])

  # Resolver el sistema Ax = b
  try:
    x = np.linalg.solve(A, b)
    print("Solución del sistema:")
    for i, valor in enumerate(x, start=1):
      # Accedemos a valor[0] porque np.linalg.solve devuelve un array 2D
      print(f"x{i} = {valor[0]:.4f}")

    return x
  except np.linalg.LinAlgError:
    print("El sistema no tiene solución o tiene infinitas soluciones.")
    return None

def graficar_soluciones(soluciones):
  if soluciones is not None:
    print("Generando gráfico de las soluciones...")

    # Crear un gráfico de barras para visualizar las soluciones
    etiquetas = [f"x{i}" for i in range(1, len(soluciones) + 1)]
    plt.bar(etiquetas, soluciones.flatten(), color=['blue', 'green', 'red'])
    plt.title("Soluciones del Sistema de Ecuaciones")
    plt.xlabel("Variables")
    plt.ylabel("Valores")
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # Guardar el gráfico como imagen
    plt.savefig("soluciones.png")
    plt.close()
    print("Gráfico guardado como 'soluciones.png'")
  else:
    print("No se puede generar el gráfico debido a la falta de soluciones.")

def guardar_resultados_csv(soluciones):
  if soluciones is not None:
    print("Guardando resultados en un archivo CSV...")

    # Escribir las soluciones en un archivo CSV
    with open("resultados.csv", mode="w", newline="") as archivo:
      escritor = csv.writer(archivo)
      escritor.writerow(["Variable", "Valor"])
      for i, valor in enumerate(soluciones, start=1):
        # Accedemos a valor[0] para obtener el escalar del array 1D que es cada elemento
        escritor.writerow([f"x{i}", f"{valor[0]:.4f}"])

    print("Resultados guardados en 'resultados.csv'")
  else:
    print("No se pueden guardar los resultados debido a la falta de soluciones.")

def main():
  print("=== Sistema de Ecuaciones Lineales ===")

  # Resolver el sistema
  soluciones = resolver_sistema()

  # Graficar las soluciones
  graficar_soluciones(soluciones)

  # Guardar los resultados en un archivo CSV
  guardar_resultados_csv(soluciones)

# Se asume que en la imagen los guiones bajos simples son por la resolución
# y representan guiones bajos dobles para el check de main estándar.
if __name__ == "__main__":
  main()