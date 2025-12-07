import socket 
import threading
import json
import os

# --- Global Constants ---
HOST = '127.0.0.1' # Localhost IP address to listen on
PORT = 3000      # Default port to listen on
CONFIG_FILE = 'config.json' # Configuration file name
BUFFER_SIZE = 1024 # Buffer size for receiving data

class P2PPeer:
    """
    A P2P peer that can act as both a server (Listener) and a client.
    """
    def __init__(self, host, port):
        self.host = host
        self.port = port
        print(f"P2P peer initialized. Listening on {self.host}:{self.port}")

    # --- Server (Listener) Logic ---

    def start_listening(self):
        """ Start a thread to continuously listen for connections."""
        # Create a new thread to run the server loop so that the main program can continue running client logic.
        listener_thread = threading.Thread(target=self._server_loop)
        listener_thread.daemon = True # Allow program to exit even if thread is running
        listener_thread.start()
        print("Server listening thread started...")

    def _server_loop(self):
        """ Main loop for the server to continuously accept connections and handle requests."""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                # Bind to the specified IP and Port
                s.bind((self.host, self.port))
                # Start listening, with a maximum of 5 queued connections
                s.listen(5)
                print(f"Server Listening on {self.host}:{self.port} ...")

                while True:
                    # Accept new connections
                    conn, addr = s.accept()
                    # Start a new thread to handle each new connection
                    client_handler = threading.Thread(target=self._handle_client, args=(conn, addr))
                    client_handler.start()
            except Exception as e:
                print(f"Failed to start server: {e}")

    def _handle_client(self, conn, addr):
        """ Handle requests from a single connected client (Peer)."""
        print(f"Connection accepted from {addr}.")
        with conn:
            try:
                # Receive data
                data = conn.recv(BUFFER_SIZE)
                if not data:
                    print(f"Connection {addr} closed or received empty data.")
                    return
                
                # Decode received data as JSON request
                request = json.loads(data.decode('utf-8'))
                print(f'received request: {request} (from {addr})')
                
                # Process the request
                response_data = self._process_request(request)

                # Send response
                response_bytes = json.dumps(response_data).encode('utf-8')
                conn.sendall(response_bytes)
                print(f'sent response: {response_data["status"]} ( to {addr})')
            except json.JSONDecodeError:
                error_response = {"status": "ERROR", "message": "Invalid JSON request format."}
                conn.sendall(json.dumps(error_response).encode('utf-8'))
            except Exception as e:
                print(f"Error handling cilent {addr}: {e}")
            finally:
                print(f"Closing connection with {addr}.")
        # Satisfies "Server can handle client disconnections" requirement

    def _process_request(self, request):
        """Process the request based on its type and fetch information from config.json to generate a response."""
        command = request.get('command')
        key = request.get('key')

        if command == 'GET_CONFIG_VALUE' and key:
            try:
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    config_data = json.load(f)
                    value = config_data.get(key)

                    if value is not None:
                        # Successfully found the value
                        return {"status": "OK", "key": key, "value": value}
                    else:
                        # Key not found
                        return {"status": "NOT_FOUND", "message": f"Key '{key}' not found in config.", "key": key}

            except FileNotFoundError:
                return {"status": "ERROR", "message": f"Config file '{CONFIG_FILE}' not found."}
            except Exception as e:
                return {"status": "ERROR", "message": f"Error reading config: {str(e)}"}
        else:
            # Unsupported or malformed request
            return {"status": "ERROR", "message": "Unsupported command or missing key."}
        
    # --- Client Logic ---
    def send_request(self, target_host, target_port, command, key=None):
        """ Actively connect to another Peer and send a request."""
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                print(f"\nAttempting to connect to target Peer: {target_host}:{target_port}...")
                s.connect((target_host, target_port))
                print(f"Connected to {target_host}:{target_port}.")

                # Create request message
                request = {"command": command}
                if key:
                    request["key"] = key

                # Send request
                request_bytes = json.dumps(request).encode('utf-8')
                s.sendall(request_bytes)
                print(f'Sent request: {request}')

                # Receive response
                response_bytes = s.recv(BUFFER_SIZE)
                response = json.loads(response_bytes.decode('utf-8'))

                print("Received response:")
                print(json.dumps(response, indent=4, ensure_ascii=False)) # Pretty print output

        except ConnectionRefusedError:
            print(f"Connection failed: Target Peer {target_host}:{target_port} refused connection (might not be running).")
        except Exception as e:
            print(f"Error during client connection or communication: {e}")     


# --- Main Program Entry Point ---

def run_peer():
    """ Run the P2P peer and provide a user interface."""
    
    # Check if configuration file exists
    if not os.path.exists(CONFIG_FILE):
        print(f"Error: Configuration file '{CONFIG_FILE}' not found. Please complete Step 1 first.")
        return

    # Initialize P2P peer
    peer = P2PPeer(HOST, PORT)

    # Start server listening thread
    peer.start_listening()

    # Main loop for client logic (CLI interface)
    while True:
        try:
            print("\n--- Please enter an operation ---")
            choice = input("Enter command (e.g., `GET_CONFIG_VALUE app_name`) or `exit`: ").strip()

            if choice.lower() == 'exit':
                print("Exiting P2P Peer application...")
                break

            parts = choice.split()
            command = parts[0].upper()

            if command == 'GET_CONFIG_VALUE' and len(parts) == 2:
                # Assume the target is another Peer, we need its Port.
                # For ease of testing, we let the user input the target Port and Key.
                try:
                    target_port = int(input("  -> Please enter the target Peer's Port (e.g., 3001): "))
                    key = parts[1]
                    # Assume the target Peer is also on localhost (127.0.0.1)
                    target_host = '127.0.0.1'
                    peer.send_request(target_host, target_port, command, key)
                except ValueError:
                    print("Invalid port number. Please enter a valid integer.")
                except Exception as e:
                    print(f"Error sending request: {e}")
            else:
                print("Unsupported command or incorrect number of arguments.")
        except KeyboardInterrupt:
            print("\nKeyboard interrupt received. Exiting...")
            break

if __name__ == '__main__':
    run_peer()