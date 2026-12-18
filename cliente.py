import requests
import random
from faker import Faker

fake = Faker("es_MX")

filas_falsas = []

for i in range(1, 50):
    filas_falsas.append(
        {
            "id_venta": i,
            "fecha": fake.date_this_year().isoformat(),
            "cliente": fake.name(),
            "correo": fake.email(),
            "ciudad": fake.city(),
            "producto": random.choice(["laptop", "smartphone", "tablet", "monitor"]),
            "fila extra": random.choice(["hombre ", "mujer", "niño", "niña"]),
            "total_mxn": round(random.uniform(350.0, 18500.0), 2),
        }
    )

paquete_json = {"filas": filas_falsas}


print(f"Enviando {len(filas_falsas)}registros falsos a Falsk...")
respuesta = requests.post("http://127.0.0.1:5000/generar-excel", json=paquete_json)

if respuesta.status_code == 200:
    with open("reporte_500_ventas.xlsx", "wb") as archivo:
        archivo.write(respuesta.content)
    print("Listo mi gente se creo reporte_500_ventas.xlsx")
else:
    print(f"Error al generar reporte", respuesta.text)
