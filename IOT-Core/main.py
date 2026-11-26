import time

from main.mqtt_client import create_connection, connect, subscribe


def main():
    connection = create_connection()
    connected = False

    try:
        connect(connection)
        connected = True
        subscribe(connection)

        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopping the program...")

    finally:
        if connected:
            print("Closing the connection...")
            connection.disconnect().result()
            print("Disconnected!")


if __name__ == "__main__":
    main()
