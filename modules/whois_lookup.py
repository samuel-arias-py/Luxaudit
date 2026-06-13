import whois
import logging

def get_whois_info(domain):
    """Realiza una consulta WHOIS para el dominio proporcionado."""
    try:
        w = whois.whois(domain)
        # Convertir a un diccionario serializable para el reporte JSON
        return {
            "domain_name": w.domain_name,
            "registrar": w.registrar,
            "creation_date": str(w.creation_date) if w.creation_date else None,
            "expiration_date": str(w.expiration_date) if w.expiration_date else None,
            "name_servers": w.name_servers,
            "status": w.status,
            "emails": w.emails,
            "org": w.org
        }
    except Exception as e:
        logging.error(f"Error en WHOIS: {str(e)}")
        return {"error": str(e)}
