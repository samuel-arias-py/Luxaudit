import ssl
import socket
import logging
from datetime import datetime

def get_ssl_info(domain):
    """Obtiene información básica del certificado SSL/TLS del dominio."""
    context = ssl.create_default_context()
    try:
        with socket.create_connection((domain, 443), timeout=10) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                
                # Formatear fechas
                not_before = datetime.strptime(cert['notBefore'], '%b %d %H:%M:%S %Y %Z')
                not_after = datetime.strptime(cert['notAfter'], '%b %d %H:%M:%S %Y %Z')
                
                return {
                    "issuer": dict(x[0] for x in cert['issuer']),
                    "subject": dict(x[0] for x in cert['subject']),
                    "version": cert.get('version'),
                    "serial_number": cert.get('serialNumber'),
                    "not_before": not_before.isoformat(),
                    "not_after": not_after.isoformat(),
                    "alt_names": [x[1] for x in cert.get('subjectAltName', [])]
                }
    except Exception as e:
        logging.error(f"Error SSL: {str(e)}")
        return {"error": str(e)}
