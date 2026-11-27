
"""
Python Networking Midterm
Part 1: TCP Server

This server listens for client connections,
receives messages, and sends responses.
"""

import socket

# Server configuration
HOST = "127.0.0.1"
PORT = 5000


def start_server():

    # Create an IPv4 TCP socket
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Allow the port to be reused
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        # Bind the server to the local address
        server.bind((HOST, PORT))

        # Listen for incoming connections
        server.listen(5)

        print(f"Server listening on {HOST}:{PORT}")
        print("Waiting for client connection...")

        while True:

            # Accept a client connection
            client, address = server.accept()

            print(f"Connected to client: {address}")

            with client:

                while True:

                    # Receive data from the client
                    data = client.recv(1024)

                    # Check if the client disconnected
                    if not data:
                        print("Client disconnected.")
                        break

                    message = data.decode("utf-8").strip()

                    print(f"Client says: {message}")

                    # Handle the exit command
                    if message.lower() == "exit":

                        response = "Goodbye! Disconnecting."

                        client.sendall(response.encode("utf-8"))

                        print("Client requested disconnection.")
                        break

                    # Send a response to the client
                    response = f"Server received: {message}"

                    client.sendall(response.encode("utf-8"))

            print("Connection closed.")
            print("Waiting for another client...")

    except OSError as error:
        print(f"Server error: {error}")

    except KeyboardInterrupt:
        print("\nServer stopped.")

    finally:
        server.close()
        print("Server socket closed.")


# Start the server
if __name__ == "__main__":
    start_server()
