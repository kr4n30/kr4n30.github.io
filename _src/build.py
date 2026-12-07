"""Genera todas las páginas de kr4n30.github.io.

Uso, desde la raíz del repositorio:  python3 _src/build.py
- Plantilla común (cabecera, pie, scripts): layout.py
- Portada, VANDALZ, privacidad vigente, contacto y 404: pages.py (+ textos largos en partials/)
- Páginas legales: legal.py
El estilo está en assets/css/ y la interacción en assets/js/ (módulos ES, sin compilación).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import legal  # noqa: E402
import pages  # noqa: E402

pages.build()
legal.build()
print("Web generada.")
