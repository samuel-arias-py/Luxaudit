import requests
import urllib3

# Desactivar advertencias de certificados no válidos para análisis pasivo/rápido
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def analyze_http(domain):
    """Analiza las cabeceras HTTP de un dominio buscando configuraciones de seguridad."""
    url = f"https://{domain}"
    results = {
        "status_code": None,
        "headers": {},
        "security_headers": {
            "Strict-Transport-Security": False,
            "Content-Security-Policy": False,
            "X-Frame-Options": False,
            "X-Content-Type-Options": False,
            "Referrer-Policy": False,
            "Permissions-Policy": False
        },
        "server": "Desconocido"
    }
    
    try:
        response = requests.get(url, timeout=10, verify=False)
        results["status_code"] = response.status_code
        results["headers"] = dict(response.headers)
        results["server"] = response.headers.get("Server", "No revelado")
        
        for header in results["security_headers"]:
            if header in response.headers:
                results["security_headers"][header] = True
                
        return results
    except Exception as e:
        return {"error": str(e)}
