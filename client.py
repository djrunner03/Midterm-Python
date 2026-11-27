
"""
Python Networking Midterm
Part 1: TCP Client

This client connects to the server,
sends messages, receives responses,
and handles connection errors.
"""

import socket

# Server connection information
HOST = "127.0.0.1"
PORT = 5000


def start_client():

    # Create an IPv4 TCP socket
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Set a connection timeout
    client.settimeout(5)

    try:
        # Connect to the server
        client.connect((HOST, PORT))

        print(f"Connected to server at {HOST}:{PORT}")
        print("You can now send messages.")
        print("Type 'exit' to disconnect.")

        while True:

            # Ask the user for a message
            message = input("\nEnter message: ").strip()

            # Do not send empty messages
            if not message:
                print("Please enter a message.")
                continue

            # Send the message to the server
            client.sendall(message.encode("utf-8"))

            # Receive the server response
            response = client.recv(1024)

            # Check whether the server disconnected
            if not response:
                print("Server disconnected.")
                break

            print("Server response:", response.decode("utf-8"))

            # Exit the program when requested
            if message.lower() == "exit":
                print("Disconnecting from server...")
                break

    except ConnectionRefusedError:
        print("Connection failed: Server is not running.")

    except socket.timeout:
        print("Connection timed out.")

    except OSError as error:
        print(f"Socket error: {error}")

    except KeyboardInterrupt:
        print("\nClient stopped by user.")

    finally:
        # Close the client connection
        client.close()
        print("Client socket closed.")


if __name__ == "__main__":
    start_client()
