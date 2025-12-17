try:
    import vamp_core
    vamp_core.iniciar_consola()
except ImportError:
    print("[!] VAMP Core not found. Running in Standard Mode...")

import asyncio

from bleak import BleakClient

MAC_ADDRESS = "E0:5A:1B:A5:00:DE"

async def inspeccionar_cerebro():
    print(f"Iniciando enlace neuronal con {MAC_ADDRESS}...")
    print("Asegurate que la app del celular esta Cerrada")

    try:
        async with BleakClient(MAC_ADDRESS) as cliente:

            if cliente.is_connected:
                print(" Conexion Establecida")
                print("Descargando mapa de servicios")
                print("-----------------------------")

                for servicio in cliente.services:
                    print(f"servicio: {servicio.uuid}")
                    print(f"Descripcion: {servicio.description}")

                    for char in servicio.characteristics:
                        print(f"--- UUIDD: {char.uuid}")
                        print(f" Propiedades: {char.properties}")
                    print("--------------------------------")

                else: 
                    print("No se pudo conectar")

    except Exception as e:
        print(f"Error de conexion: {e}")
if __name__== "__main__":
    asyncio.run(inspeccionar_cerebro())
    input("\Presiona Enter para salir...")