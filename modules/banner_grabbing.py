import socket
import logging

def grab_banners(domain, ports=[21, 22, 25, 80, 443, 3306, 8080]):
    """Intenta capturar banners de servicios en puertos comunes."""
    results = {}
    
    # Obtener IP del dominio primero
    try:
        ip = socket.gethostbyname(domain)
    except socket.gaierror:
        return {"error": f"No se pudo resolver la IP para {domain}"}

    for port in ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(2)
                if s.connect_ex((ip, port)) == 0:
                    # Puerto abierto
                    try:
                        # Algunos servicios envían el banner al conectar
                        # Para otros como HTTP, podríamos enviar algo (opcional para OSINT pasivo)
                        s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                        banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
                        results[port] = banner if banner else "Abierto (Sin banner)"
                    except:
                        results[port] = "Abierto (No se pudo capturar banner)"
        except Exception as e:
            logging.debug(f"Error capturando banner en puerto {port}: {str(e)}")
            
    return results
