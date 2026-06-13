import argparse
import sys
import os
from datetime import datetime
from rich.console import Console
from rich.panel import Panel

# Importar módulos locales
from modules.whois_lookup import get_whois_info
from modules.dns_enum import enumerate_dns
from modules.subdomain_scanner import scan_subdomains
from modules.http_analysis import analyze_http
from modules.ssl_info import get_ssl_info
from modules.banner_grabbing import grab_banners
from modules.report_generator import display_terminal_report, generate_json_report, generate_txt_report

console = Console()

BANNER = """
[bold cyan]
  _      _    _  __   __    _    _   _  ____   ___  _____ 
 | |    | |  | | \ \ / /   / \  | | | ||  _ \ |_ _||_   _|
 | |    | |  | |  \ V /   / _ \ | | | || | | | | |   | |  
 | |___ | |__| |   | |   / ___ \| |_| || |_| | | |   | |  
 |_____| \____/    |_|  /_/   \_\\____/ |____/ |___|  |_|  
[/bold cyan]
[bold white]Luxentium Luxaudit - Professional OSINT Auditing Tool[/bold white]
[italic blue]Versión 1.0.0 | Desarrollado para Auditorías de Reconocimiento Pasivo[/italic blue]
made by Samuel
https://github.com/samuel-arias-py
"""

def main():
    parser = argparse.ArgumentParser(description="Luxaudit - Herramienta OSINT Profesional de Luxentium")
    parser.add_argument("-t", "--target", required=True, help="Dominio objetivo (ej: example.com)")
    parser.add_argument("-o", "--output", help="Ruta para guardar el reporte (ej: reporte.json o reporte.txt)")
    parser.add_argument("-v", "--verbose", action="store_true", help="Mostrar información detallada")
    
    args = parser.parse_args()
    target = args.target

    console.print(BANNER)
    console.print(f"[bold green][*][/bold green] Iniciando auditoría para: [bold white]{target}[/bold white]\n")

    report_data = {
        "target": target,
        "timestamp": datetime.now().isoformat(),
        "whois": {},
        "dns": {},
        "subdomains": [],
        "http": {},
        "ssl": {},
        "banners": {}
    }

    try:
        # 1. WHOIS
        console.print("[yellow][*][/yellow]  WHOIS...")
        report_data["whois"] = get_whois_info(target)

        # 2. DNS
        console.print("[yellow][*][/yellow] Enumerando DNS...")
        report_data["dns"] = enumerate_dns(target)

        # 3. HTTP Analysis
        console.print("[yellow][*][/yellow] Analizando  HTTP...")
        report_data["http"] = analyze_http(target)

        # 4. SSL Info
        console.print("[yellow][*][/yellow] Obteniendo SSL/TLS...")
        report_data["ssl"] = get_ssl_info(target)

        # 5. Banner Grabbing
        console.print("[yellow][*][/yellow] Realizando TCP ...")
        report_data["banners"] = grab_banners(target)

        # 6. Subdomain Discovery (puede tardar más)
        console.print("[yellow][*][/yellow] Buscando subdominios (esto tarda)...")
        report_data["subdomains"] = scan_subdomains(target)

        # Mostrar reporte en terminal
        display_terminal_report(report_data)

        # Guardar reporte si se solicita
        if args.output:
            if args.output.endswith('.json'):
                if generate_json_report(report_data, args.output):
                    console.print(f"\n[bold green][+][/bold green] Reporte guardado en: {args.output}")
            elif args.output.endswith('.txt'):
                if generate_txt_report(report_data, args.output):
                    console.print(f"\n[bold green][+][/bold green] Reporte guardado en: {args.output}")
            else:
                # Por defecto JSON si la extensión no es clara
                output_file = args.output + ".json"
                generate_json_report(report_data, output_file)
                console.print(f"\n[bold green][+][/bold green] Reporte guardado en: {output_file}")

    except KeyboardInterrupt:
        console.print("\n[bold red][!][/bold red] Auditoría interrumpida.")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[bold red][!][/bold red] Error: {str(e)}")
        sys.exit(1)

    console.print(f"\n[bold cyan][*] Auditoría completada.[/bold cyan]")

if __name__ == "__main__":
    main()
