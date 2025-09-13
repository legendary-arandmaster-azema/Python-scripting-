import tkinter as tk
from tkinter import scrolledtext, messagebox
import socket
import threading

class SocketToolGUI:
    def __init__(self, master):
        """
        Initializes the GUI application.

        Args:
            master: The root Tkinter window.
        """
        self.master = master
        master.title("Python Socket Tool")
        master.geometry("800x700") # Set initial window size
        master.resizable(True, True) # Allow resizing

        # Configure grid weights to make the layout responsive
        master.grid_rowconfigure(0, weight=0) # Input frame
        master.grid_rowconfigure(1, weight=1) # Output frame
        master.grid_columnconfigure(0, weight=1)

        # --- Input Frame ---
        self.input_frame = tk.LabelFrame(master, text="Input Parameters", padx=10, pady=10)
        self.input_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        self.input_frame.grid_columnconfigure(1, weight=1) # Make entry fields expand

        # Host Input
        tk.Label(self.input_frame, text="Host:").grid(row=0, column=0, sticky="w", pady=2)
        self.host_entry = tk.Entry(self.input_frame, width=40)
        self.host_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=2)
        self.host_entry.insert(0, "google.com") # Default value

        # Port Input
        tk.Label(self.input_frame, text="Port:").grid(row=1, column=0, sticky="w", pady=2)
        self.port_entry = tk.Entry(self.input_frame, width=40)
        self.port_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=2)
        self.port_entry.insert(0, "80") # Default value

        # Service Input
        tk.Label(self.input_frame, text="Service:").grid(row=2, column=0, sticky="w", pady=2)
        self.service_entry = tk.Entry(self.input_frame, width=40)
        self.service_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=2)
        self.service_entry.insert(0, "http") # Default value

        # Start Port Input
        tk.Label(self.input_frame, text="Start Port:").grid(row=3, column=0, sticky="w", pady=2)
        self.start_port_entry = tk.Entry(self.input_frame, width=40)
        self.start_port_entry.grid(row=3, column=1, sticky="ew", padx=5, pady=2)
        self.start_port_entry.insert(0, "1") # Default value

        # End Port Input
        tk.Label(self.input_frame, text="End Port:").grid(row=4, column=0, sticky="w", pady=2)
        self.end_port_entry = tk.Entry(self.input_frame, width=40)
        self.end_port_entry.grid(row=4, column=1, sticky="ew", padx=5, pady=2)
        self.end_port_entry.insert(0, "100") # Default value

        # Number of Ports Input (for selected_port_scanners - though this will be handled differently in GUI)
        # For selected_port_scanners, we'll use a comma-separated list in the port entry.
        tk.Label(self.input_frame, text="Selected Ports (comma-separated):").grid(row=5, column=0, sticky="w", pady=2)
        self.selected_ports_entry = tk.Entry(self.input_frame, width=40)
        self.selected_ports_entry.grid(row=5, column=1, sticky="ew", padx=5, pady=2)
        self.selected_ports_entry.insert(0, "21,22,23,80,443") # Default value

        # --- Buttons Frame ---
        self.buttons_frame = tk.Frame(master, padx=10, pady=5)
        self.buttons_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.buttons_frame.grid_columnconfigure(0, weight=1) # Make buttons expand horizontally

        # Buttons for each function
        self.btn_simple_connection = tk.Button(self.buttons_frame, text="1) Check Host Reachability", command=self.run_simple_connection)
        self.btn_simple_connection.grid(row=0, column=0, sticky="ew", pady=2)

        self.btn_get_ip = tk.Button(self.buttons_frame, text="2) Get IP Address of Host", command=self.run_get_ip_add_of_host)
        self.btn_get_ip.grid(row=1, column=0, sticky="ew", pady=2)

        self.btn_get_port_service = tk.Button(self.buttons_frame, text="3) Get Port Number of Service", command=self.run_get_port_number_of_service)
        self.btn_get_port_service.grid(row=2, column=0, sticky="ew", pady=2)

        self.btn_get_service_port = tk.Button(self.buttons_frame, text="4) Get Service Name by Port", command=self.run_get_service_name_of_port)
        self.btn_get_service_port.grid(row=3, column=0, sticky="ew", pady=2)

        self.btn_single_port_scan = tk.Button(self.buttons_frame, text="5) Single Port Scan", command=self.run_single_port_scan)
        self.btn_single_port_scan.grid(row=4, column=0, sticky="ew", pady=2)

        self.btn_selected_port_scan = tk.Button(self.buttons_frame, text="6) Selected Ports Scan", command=self.run_selected_port_scanners)
        self.btn_selected_port_scan.grid(row=5, column=0, sticky="ew", pady=2)

        self.btn_range_port_scan = tk.Button(self.buttons_frame, text="7) Range Port Scan", command=self.run_range_port_scan)
        self.btn_range_port_scan.grid(row=6, column=0, sticky="ew", pady=2)

        self.btn_clear_output = tk.Button(self.buttons_frame, text="Clear Output", command=self.clear_output)
        self.btn_clear_output.grid(row=7, column=0, sticky="ew", pady=5)


        # --- Output Frame ---
        self.output_frame = tk.LabelFrame(master, text="Output", padx=10, pady=10)
        self.output_frame.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
        self.output_frame.grid_rowconfigure(0, weight=1)
        self.output_frame.grid_columnconfigure(0, weight=1)

        self.output_text = scrolledtext.ScrolledText(self.output_frame, wrap=tk.WORD, width=80, height=20)
        self.output_text.grid(row=0, column=0, sticky="nsew")
        self.output_text.config(state=tk.DISABLED) # Make it read-only

    def update_output(self, message):
        """Appends a message to the output text area."""
        self.output_text.config(state=tk.NORMAL)
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END) # Scroll to the end
        self.output_text.config(state=tk.DISABLED)

    def clear_output(self):
        """Clears all text from the output area."""
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.config(state=tk.DISABLED)

    def show_error(self, title, message):
        """Displays an error message box."""
        messagebox.showerror(title, message)

    def validate_port(self, port_str):
        """Validates if a string is a valid port number (1-65535)."""
        try:
            port = int(port_str)
            if 1 <= port <= 65535:
                return port
            else:
                self.show_error("Invalid Port", "Port number must be between 1 and 65535.")
                return None
        except ValueError:
            self.show_error("Invalid Input", "Port must be a valid integer.")
            return None

    def validate_host(self, host):
        """Validates if a host string is not empty."""
        if not host.strip():
            self.show_error("Invalid Input", "Host cannot be empty.")
            return None
        return host.strip()

    # --- Wrapper functions for threading ---
    def run_simple_connection(self):
        host = self.validate_host(self.host_entry.get())
        if host:
            self.update_output(f"Checking connection to host: {host}...")
            threading.Thread(target=self._simple_connection, args=(host,)).start()

    def run_get_ip_add_of_host(self):
        host = self.validate_host(self.host_entry.get())
        if host:
            self.update_output(f"Getting IP address for host: {host}...")
            threading.Thread(target=self._get_ip_add_of_host, args=(host,)).start()

    def run_get_port_number_of_service(self):
        service = self.service_entry.get().strip()
        if not service:
            self.show_error("Invalid Input", "Service name cannot be empty.")
            return
        self.update_output(f"Getting port number for service: {service}...")
        threading.Thread(target=self._get_port_number_of_service, args=(service,)).start()

    def run_get_service_name_of_port(self):
        port_str = self.port_entry.get()
        port = self.validate_port(port_str)
        if port is not None:
            self.update_output(f"Getting service name for port: {port}...")
            threading.Thread(target=self._get_service_name_of_port, args=(port,)).start()

    def run_single_port_scan(self):
        host = self.validate_host(self.host_entry.get())
        port_str = self.port_entry.get()
        port = self.validate_port(port_str)
        if host and port is not None:
            self.update_output(f"Scanning single port {port} on host: {host}...")
            threading.Thread(target=self._single_port_scan, args=(host, port,)).start()

    def run_selected_port_scanners(self):
        host = self.validate_host(self.host_entry.get())
        ports_str = self.selected_ports_entry.get()
        if not ports_str.strip():
            self.show_error("Invalid Input", "Selected ports cannot be empty.")
            return

        try:
            ports = [self.validate_port(p.strip()) for p in ports_str.split(',') if p.strip()]
            if None in ports: # If any port validation failed
                return
            ports = [p for p in ports if p is not None] # Filter out any None from validation
        except Exception:
            self.show_error("Invalid Input", "Selected ports must be a comma-separated list of integers.")
            return

        if host and ports:
            self.update_output(f"Scanning selected ports {ports} on host: {host}...")
            threading.Thread(target=self._selected_port_scanners, args=(host, ports,)).start()

    def run_range_port_scan(self):
        host = self.validate_host(self.host_entry.get())
        start_port_str = self.start_port_entry.get()
        end_port_str = self.end_port_entry.get()

        start_port = self.validate_port(start_port_str)
        end_port = self.validate_port(end_port_str)

        if host and start_port is not None and end_port is not None:
            if start_port > end_port:
                self.show_error("Invalid Range", "Start port must be less than or equal to end port.")
                return
            self.update_output(f"Scanning port range {start_port}-{end_port} on host: {host}...")
            threading.Thread(target=self._range_port_scan, args=(host, start_port, end_port,)).start()

    # --- Modified original functions to update GUI ---
    def _simple_connection(self, host):
        """1) Check if host is reachable (host-level connection test)"""
        s = None
        try:
            ip = socket.gethostbyname(host)
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            s.connect((ip, 80))
            self.update_output(f"Host '{host}' is reachable. IP: {ip}")
        except Exception as e:
            self.update_output(f"Failed to reach host '{host}'. Reason: {e}")
        finally:
            if s:
                s.close()

    def _get_ip_add_of_host(self, host):
        """2) Get IP address of specific Host"""
        try:
            ip_address = socket.gethostbyname(host)
            self.update_output(f"The IP address of the host '{host}' is: {ip_address}")
            return ip_address
        except socket.gaierror as e:
            self.update_output(f"Error resolving hostname '{host}': {e}")
            return None

    def _get_port_number_of_service(self, service):
        """3) Get port number of specific service"""
        try:
            port_number = socket.getservbyname(service)
            self.update_output(f"The port number for service '{service}' is: {port_number}")
            return port_number
        except Exception as e:
            self.update_output(f"Could not get port for service '{service}'. Reason: {e}")
            return None

    def _get_service_name_of_port(self, port):
        """4) Get service name by port"""
        try:
            service_name = socket.getservbyport(port)
            self.update_output(f"The service running on port {port} is: {service_name}")
            return service_name
        except Exception as e:
            self.update_output(f"Could not get service name for port {port}. Reason: {e}")
            return None

    def _single_port_scan(self, host, port):
        """5) Port scanner on single port"""
        s = None
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            s.connect((host, port))
            self.update_output(f"Port {port} is OPEN on {host}")
        except Exception: # Catch all exceptions for connection issues
            self.update_output(f"Port {port} is CLOSED on {host}")
        finally:
            if s:
                s.close()

    def _selected_port_scanners(self, host, ports):
        """6) Selected port numbers scan"""
        try:
            ip = socket.gethostbyname(host)
        except socket.gaierror:
            self.update_output(f"Cannot resolve host: {host}")
            return

        self.update_output(f"\nStarting scan on {host} for selected ports...\n")
        for port in ports:
            s = None
            try:
                s = socket.socket()
                s.settimeout(1)
                s.connect((host, port))
                self.update_output(f"Port {port} is OPEN")
            except Exception:
                self.update_output(f"Port {port} is CLOSED") # Explicitly state closed
                continue
            finally:
                if s:
                    s.close()
        self.update_output(f"Selected port scan on {host} complete.")


    def _range_port_scan(self, host, start_port, end_port):
        """7) Range port scanner"""
        try:
            ip = socket.gethostbyname(host)
        except socket.gaierror:
            self.update_output(f"Cannot resolve host: {host}")
            return

        self.update_output(f"\nScanning ports from {start_port} to {end_port} on {host}...\n")
        for port in range(start_port, end_port + 1):
            s = None
            try:
                s = socket.socket()
                s.settimeout(1)
                s.connect((host, port))
                self.update_output(f"Port {port} is OPEN")
            except Exception:
                self.update_output(f"Port {port} is CLOSED") # Explicitly state closed
                continue
            finally:
                if s:
                    s.close()
        self.update_output(f"Range port scan on {host} complete.")


# Main part of the script to run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = SocketToolGUI(root)
    root.mainloop()
