# Luxaudit - Luxentium OSINT Auditing Tool

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

**Luxaudit** es una herramienta profesional de línea de comandos (CLI) diseñada para realizar auditorías de reconocimiento pasivo (OSINT) sobre dominios objetivos. Desarrollada bajo la marca **Luxentium**, esta herramienta permite recopilar información crítica sin interactuar de manera intrusiva con la infraestructura del objetivo.

## 🚀 Características

- 🔍 **WHOIS Lookup**: Información de registro, fechas de expiración y servidores de nombres.
- 🌐 **Enumeración DNS**: Extracción de registros A, MX, TXT y NS.
- 📂 **Descubrimiento de Subdominios**: Búsqueda mediante ataque de diccionario optimizado.
- 🛡️ **Análisis HTTP**: Verificación de cabeceras de seguridad (HSTS, CSP, X-Frame, etc.).
- 📜 **Información SSL/TLS**: Detalles del certificado, emisor y fechas de validez.
- 📡 **Banner Grabbing**: Probing básico de puertos TCP comunes para identificación de servicios.
- 📊 **Reportes Estructurados**: Salida visualmente atractiva en terminal y generación de archivos en `.txt` o `.json`.

## 🛠️ Instalación

1. Clona este repositorio:
   ```bash
   git clone https://github.com/Luxentium/luxaudit.git
   cd luxaudit
   ```

2. Instala las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```

## 📖 Uso

### Auditoría Básica
Para ejecutar un escaneo rápido sobre un dominio:
```bash
python luxaudit.py --target example.com
```

### Generar Reporte
Para guardar los resultados en un archivo JSON o de texto:
```bash
python luxaudit.py --target example.com --output reporte.json
python luxaudit.py --target example.com --output reporte.txt
```

### Opciones de CLI
| Flag | Descripción |
|------|-------------|
| `-t, --target` | **Requerido**. El dominio objetivo a auditar. |
| `-o, --output` | Ruta y nombre del archivo para guardar el reporte. |
| `-v, --verbose`| Habilita el modo detallado (opcional). |
| `-h, --help`   | Muestra el mensaje de ayuda. |

## 📁 Estructura del Proyecto

```text
luxaudit/
├── modules/                # Módulos de auditoría individuales
│   ├── banner_grabbing.py
│   ├── dns_enum.py
│   ├── http_analysis.py
│   ├── report_generator.py
│   ├── ssl_info.py
│   ├── subdomain_scanner.py
│   ├── whois_lookup.py
│   └── wordlist.txt        # Diccionario para subdominios
├── .env.example            # Ejemplo de configuración de entorno
├── luxaudit.py             # Punto de entrada principal
├── README.md               # Documentación
└── requirements.txt        # Dependencias de Python
```

## ⚖️ Aviso Legal

Esta herramienta ha sido creada estrictamente para fines educativos y auditorías de seguridad autorizadas. El uso de **Luxaudit** para actividades ilegales es responsabilidad exclusiva del usuario. **Luxentium** no se hace responsable por el mal uso de esta herramienta.

---
*Developed by Luxentium - Security through Intelligence.*
