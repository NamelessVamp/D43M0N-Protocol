try:
    import vamp_core
    vamp_core.iniciar_consola()
except ImportError:
    print("[!] VAMP Core not found. Running in Standard Mode...")

import asyncio
from bleak import BleakClient


MAC_ADDRESS = "E0:5A:1B:A5:00:DE"

CHARACTERISTIC_UUID = "0000ffe1-0000-1000-8000-00805f9b34fb"

def callback_notificacion(sender, data):
    """
    Esta función se activa cada vez que EMO dice algo.
    Convertimos los bytes crudos a Hexadecimal para que se vean cool.
    """
    hex_data = data.hex()
    formateado = " ".join([hex_data[i:i+2] for i in range(0, len(hex_data), 2)])
    print(f"[EMO DICE]: {formateado}")

async def espiar_emo():
        print(f"Conectado con {MAC_ADDRESS}...")

        try:
            async with BleakClient(MAC_ADDRESS) as client:
                if client.is_connected:
                    print("ENLACE SEGURO. INTERCEPTANDO TRAFICO")
                    print("AHORA: Tocale la cabeza o has que se mueva")

                    await client.start_notify(CHARACTERISTIC_UUID, callback_notificacion)

                    for i in range(30, 0, -1):
                        print(f"Escuchando...{i}s")
                        await asyncio.sleep(1)

                    await client.stop_notify(CHARACTERISTIC_UUID)
                    print("FIN DE LA COMUNICAION")

        except Exception as e:
            print(f"Error de conexion: {e}")

if __name__ == "__main__":
        try:
            asyncio.run(espiar_emo())
        except KeyboardInterrupt:
            print("\n[!] Interrupcion por teclado. Saliendo...")
        except Exception as e:
            print(f"[!] Ocurrio un error: {e}")
        input("\nPresiona Enter para salir...")
    