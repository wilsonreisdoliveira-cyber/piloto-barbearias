import json
import re
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "barbearia.json").read_text(encoding="utf-8"))
name, city, description, hours = (
    escape(data[key]) for key in ("nome", "cidade", "descricao", "horario")
)
services = "".join(f"<li>{escape(service)}</li>" for service in data["servicos"])
demo = data["demonstracao"]
phone = data["whatsapp"]
if not demo and not re.fullmatch(r"55[1-9][0-9]{10}", phone):
    raise ValueError("Informe um celular brasileiro com DDI e DDD.")
label = "<p>DEMONSTRAÇÃO · NEGÓCIO FICTÍCIO</p>" if demo else ""
booking = "" if demo else f'<a href="https://wa.me/{phone}">Agendar pelo WhatsApp</a>'
page = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name}</title>
<style>
* {{ box-sizing: border-box }}
body {{ margin: 0; background: #171819; color: #faf4e9; font: 1.1rem/1.6 system-ui, sans-serif }}
main {{ max-width: 70rem; margin: auto; padding: 2rem clamp(1.25rem, 6vw, 5rem) }}
header {{ padding: clamp(3rem, 9vw, 8rem) 0 3rem; border-bottom: 1px solid #666 }}
header p {{ color: #ded4c6; max-width: 32rem }}
h1 {{ font-size: clamp(3rem, 9vw, 7rem); line-height: .98; letter-spacing: -.055em; margin: 1rem 0 }}
ul {{ padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 1rem }}
li {{ border: 1px solid #666; border-radius: .5rem; padding: .75rem 1.1rem }}
a {{ display: inline-block; background: #ebbb76; color: #171819; font-weight: 700; padding: .75rem 1rem; border-radius: .5rem }}
</style>
</head>
<body><main>
<header>{label}<p>{city}</p><h1>{name}</h1><p>{description}</p>{booking}</header>
<section><h2>Serviços</h2><ul>{services}</ul></section>
<section><h2>Horário</h2><p>{hours}</p></section>
</main></body></html>
"""
output = root / "dist"
output.mkdir(exist_ok=True)
(output / "index.html").write_text(page, encoding="utf-8")
