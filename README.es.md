<div align="center">

# 📄 mcp-docs

**Dale a cualquier agente de IA la capacidad de leer tus documentos — facturas, contratos, PDFs — y devolver datos estructurados y limpios.**

[![CI](https://github.com/joseluis1212/mcp-docs/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/joseluis1212/mcp-docs/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/joseluis1212/mcp-docs/branch/main/graph/badge.svg)](https://codecov.io/gh/joseluis1212/mcp-docs)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![MCP compatible](https://img.shields.io/badge/MCP-compatible-8A2BE2.svg)](https://modelcontextprotocol.io)
[![Docker ready](https://img.shields.io/badge/docker-ready-2496ED.svg)](https://www.docker.com/)

[English](README.md) · [Inicio rápido](#-inicio-rápido) · [Características](#-características) · [Autoalojamiento](#-autoalojamiento)

</div>

---

## 🎯 El problema

Toda empresa tiene una carpeta llena de PDFs — facturas, contratos, recibos — y todo agente de IA es ciego a ellos. Construir una integración de extracción de documentos desde cero implica: parsear PDFs, promptear un LLM, validar la salida, manejar errores y cablearlo en tu agente. **Lo haces una vez por cliente y una vez por proyecto. Es el mismo código cada vez.**

**mcp-docs** es un servidor Model Context Protocol que lo hace una vez, bien hecho. Apunta tu agente a él y puede extraer datos estructurados de cualquier documento.

## ✨ Características

- **📄 PDF → JSON estructurado** — extrae facturas, contratos y recibos con el esquema que definas.
- **🔌 Funciona con cualquier cliente MCP** — Claude Desktop, Cursor, Cline y todo lo que hable MCP.
- **🔒 Corre local, con tus claves** — autoaloja con `docker compose up`. Tus documentos nunca salen de tu máquina.
- **🧩 Trae tu propio LLM** — OpenAI, Anthropic u Ollama local vía variables de entorno.
- **⚡ Arranque sin configuración** — un comando, una API key, listo.

## 🚀 Inicio rápido

**1. Clona y configura**

```bash
git clone https://github.com/joseluis1212/mcp-docs.git
cd mcp-docs
cp .env.example .env
# agrega tu API key del LLM en .env
mkdir -p documents && cp tu-factura.pdf documents/
```

**2. Compila una vez**

```bash
docker compose build
```

**3. Conecta tu cliente** — añade esto al config de Claude Desktop:

```json
{
  "mcpServers": {
    "docs": {
      "command": "docker",
      "args": [
        "compose",
        "-f", "/ruta/absoluta/a/mcp-docs/docker-compose.yml",
        "run", "--rm", "-T", "mcp-docs"
      ]
    }
  }
}
```

Reinicia Claude Desktop. Pídele que extraiga una factura. 🎉

> **¿Por qué `-T`?** MCP habla por stdin/stdout. Un pseudo-TTY corrompe ese flujo. `-T` desactiva la asignación de TTY — sin esto, el cliente ve salida basura. Es la razón #1 por la que un setup MCP sobre Docker parece "roto".

## 🧰 Herramientas expuestas

| Herramienta | Descripción | Entrada | Salida |
|---|---|---|---|
| `extract_invoice_tool` | Extrae proveedor, ítems, totales, fechas | `pdf_path` | JSON estructurado |
| `extract_contract_tool` | Extrae partes, plazo, cláusulas, fechas | `pdf_path` | JSON estructurado |
| `extract_generic_tool` | Extrae los campos que describas | `pdf_path`, `fields[]` | JSON estructurado |

Las rutas se resuelven dentro del contenedor bajo `/documents/`. Ejemplo: `"documents/factura.pdf"`.

## 🏠 Autoalojamiento

mcp-docs es **gratuito y open source (MIT)**. Autoalójalo, modifícalo, publícalo.

Para equipos que quieren cero operación, ofrecemos una **versión alojada** con API key, facturación por uso y endpoint gestionado — más **Enterprise** con SSO, logs de auditoría y retención configurable.

→ *Lista de espera del alojado: [tu-link-aquí]*

Ver [SECURITY.md](SECURITY.md) para el modelo de confianza y checklist de hardening.

## 🤝 Contribuir

¡PRs bienvenidos! Mira [CONTRIBUTING.md](CONTRIBUTING.md) para setup y guías. Los *good first issues* están etiquetados [`good first issue`](https://github.com/joseluis1212/mcp-docs/labels/good%20first%20issue).

## 📄 Licencia

MIT — ver [LICENSE](LICENSE).

---

<div align="center">

**Si mcp-docs te ahorra tiempo, dale una ⭐ — ayuda a que otros lo encuentren.**

</div>
