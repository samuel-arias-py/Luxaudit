import json
import os
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def generate_json_report(data, filename):
    """Genera un reporte en formato JSON."""
    try:
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        console.print(f"[bold red]Error al generar reporte JSON:[/bold red] {str(e)}")
        return False

def generate_txt_report(data, filename):
    """Genera un reporte en formato TXT legible."""
    try:
        with open(filename, 'w') as f:
            f.write(f"=== Luxaudit OSINT Report: {data['target']} ===\n")
            f.write(f"Timestamp: {data['timestamp']}\n\n")
            
            for section, content in data.items():
                if section in ['target', 'timestamp']: continue
                f.write(f"--- {section.upper()} ---\n")
                f.write(f"{json.dumps(content, indent=2)}\n\n")
        return True
    except Exception as e:
        console.print(f"[bold red]Error al generar reporte TXT:[/bold red] {str(e)}")
        return False

def display_terminal_report(data):
    """Muestra un reporte estilizado en la terminal usando rich."""
    console.print(Panel(f"[bold cyan]Resultados de Auditoría para: {data['target']}[/bold cyan]", title="Luxentium Luxaudit"))
    
    # DNS Table
    if data.get('dns'):
        table = Table(title="DNS Records")
        table.add_column("Tipo", style="magenta")
        table.add_column("Registros", style="green")
        for record_type, values in data['dns'].items():
            table.add_row(record_type, "\n".join(values) if values else "N/A")
        console.print(table)

    # HTTP Table
    if data.get('http') and "error" not in data['http']:
        table = Table(title="HTTP Security Analysis")
        table.add_column("Cabecera", style="magenta")
        table.add_column("Estado", style="green")
        for header, present in data['http']['security_headers'].items():
            status = "[bold green]Presente[/bold green]" if present else "[bold red]Faltante[/bold red]"
            table.add_row(header, status)
        console.print(table)
        console.print(f"Servidor Detectado: [bold yellow]{data['http']['server']}[/bold yellow]\n")

    # SSL Info
    if data.get('ssl') and "error" not in data['ssl']:
        console.print(Panel(
            f"Emisor: {data['ssl']['issuer'].get('commonName', 'N/A')}\n"
            f"Vence: {data['ssl']['not_after']}\n"
            f"Nombres Alt: {', '.join(data['ssl']['alt_names'][:5])}...",
            title="SSL/TLS Certificate"
        ))

    # Banners
    if data.get('banners'):
        table = Table(title="Banners & Open Ports")
        table.add_column("Puerto", style="magenta")
        table.add_column("Banner/Servicio", style="green")
        for port, banner in data['banners'].items():
            table.add_row(str(port), banner)
        console.print(table)

    # Subdomains
    if data.get('subdomains'):
        console.print(f"\n[bold cyan]Subdominios Encontrados ({len(data['subdomains'])}):[/bold cyan]")
        for sub in data['subdomains']:
            console.print(f" - {sub}")
