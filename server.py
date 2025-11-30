import asyncio
import statistics

HOST = "127.0.0.1"
PORT = 8888

INITIAL_VALUES = 10
THRESHOLD = 3


async def handle_client(reader, writer):
    print("Client conectat.")
    values = []

    while True:
        try:
            data = await reader.readline()
            if not data:
                break

            value_str = data.decode().strip()
            value = float(value_str)

            if len(values) < INITIAL_VALUES:
                values.append(value)
                print(f"Valoare inițială: {value}")
            else:
                mean = statistics.mean(values)
                stdev = statistics.stdev(values)

                # detectare anomalie
                if abs(value - mean) > THRESHOLD * stdev:
                    print(f"⚠️ ANOMALIE detectată: {value} (mean={mean:.4f}, stdev={stdev:.4f})")
                else:
                    values.append(value)

        except Exception as e:
            print("Eroare:", e)
            break

    print("Client deconectat.")
    writer.close()
    await writer.wait_closed()


async def main():
    server = await asyncio.start_server(handle_client, HOST, PORT)
    print(f"Server pornit pe {HOST}:{PORT}")

    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
