import dns.resolver
import logging

def enumerate_dns(domain):
    """Enumera registros DNS (A, MX, TXT, NS) para un dominio."""
    records = ["A", "MX", "TXT", "NS"]
    results = {}
    
    for record in records:
        try:
            answers = dns.resolver.resolve(domain, record)
            results[record] = [str(data) for data in answers]
        except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.resolver.Timeout):
            results[record] = []
        except Exception as e:
            logging.error(f"Error DNS ({record}): {str(e)}")
            results[record] = []
            
    return results
