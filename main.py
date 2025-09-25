# ============================================================
# Proyecto: Taller de Git y Python
# Integrantes:
#   - Yaider Martínez
#   - Juan Esteban Pacheco
#   - Alan Andrés Orozco Sánchez
# ============================================================

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def dividir(a, b):
    if b == 0:
        return "Error: no se puede dividir entre 0"
    return a / b

if __name__ == "__main__":
    print("Prueba de suma:", suma(5, 3))
    print("Prueba de resta:", resta(5, 3))
    print("División:", dividir(6, 2))

