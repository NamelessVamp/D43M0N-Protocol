try:
    import vamp_core
    vamp_core.iniciar_consola()
except ImportError:
    print("[!] VAMP Core not found. Running in Standard Mode...")

import asyncio
from bleak import BleakClient

MAC_ADDRESS = "E0:5A:1B:A5:00:DE"

CHARACTERISTIC_UUID = "0000ffe1-0000-1000-8000-00805f9b34fb"

async def inyectar_virus():
    print(f"Preparando para inyectar virus en {MAC_ADDRESS}...")

    try:
        async with BleakClient(MAC_ADDRESS) as client:
            if client.is_connected:
                print("ENLACE ESTABLECIDO.")
                comando_hex="DDCC000000030100000000000000000000000000"

                paquete_bytes = bytes.fromhex(comando_hex)

                await client.write_gatt_char(CHARACTERISTIC_UUID, paquete_bytes)

                print("Paquete Inyectado, Observa a EMO")

                await asyncio.sleep(3)
                print("Desconectado")
            else:
                print("No se pudo conectar")
    except Exception as e:
        print(f"Error de conexion: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(inyectar_virus())
    except Exception as e:
        print(e)
    input("\nPresiona enter para salir")