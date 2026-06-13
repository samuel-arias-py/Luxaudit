import dns.resolver
import os

def scan_subdomains(domain, wordlist_path=None):
    """Descubre subdominios usando un ataque de diccionario."""
    if not wordlist_path:
        # Por defecto usar el archivo en el mismo directorio que el módulo
        wordlist_path = os.path.join(os.path.dirname(__file__), 'wordlist.txt')
    
    found_subdomains = []
    
    if not os.path.exists(wordlist_path):
        return {"error": "Archivo de wordlist no encontrado"}

    try:
        with open(wordlist_path, 'r') as f:
            subdomains = [line.strip() for line in f if line.strip()]
            
        for sub in subdomains:
            target = f"{sub}.{domain}"
            try:
                # Intentamos resolver el subdominio
                dns.resolver.resolve(target, 'A')
                found_subdomains.append(target)
            except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer, dns.resolver.Timeout):
                continue
            except Exception:
                continue
                
        return found_subdomains
    except Exception as e:
        return {"error": str(e)}
