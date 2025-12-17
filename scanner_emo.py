import asyncio
from bleak import BleakScanner

async def buscar_objetivo():
    print("Inciando escaneo de dispositivos BLE... buscando a EMO")

    dispositivos = await BleakScanner.discover(timeout=5.0)

    encontrado = False
    for d in dispositivos:

        if d.name and "EMO" in d.name:
            print("----------------------------------")
            print(f"Objetivo encontrado! {d.name}")
            print(f"direccion (MAC/UUID): {d.address}")
            print(f"señal: {d.rssi} dbm")
            print("----------------------------------")
            encontrado = True

        if not encontrado:
            print("No se detecto EMO durante el escaneo.")
if __name__ == "__main__":
    try: 
        asyncio.run(buscar_objetivo())
    except Exception as e:
        print(f"Ocurrió un error durante el escaneo: {e}")
    input ("\Presiona Enter para salir...")
