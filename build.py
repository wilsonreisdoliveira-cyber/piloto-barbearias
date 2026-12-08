import json
import re
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "barbearia.json").read_text(encoding="utf-8"))
name, city, description, hours = (
    escape(data[key]) for key in ("nome", "cidade", "descricao", "horario")
)
demo = data["demonstracao"]
phone = data["whatsapp"]
if not demo and not re.fullmatch(r"55[1-9][0-9]{10}", phone):
    raise ValueError("Informe um celular brasileiro com DDI e DDD.")

photos = (
    "1686671805337-7d8aa64b965f",
    "1703792686658-24e62d626ed2",
    "1503951914875-452162b0f3f1",
)
details = {
    "Corte": "Da tesoura ao degradê, um corte pensado para o seu estilo.",
    "Barba": "Contorno preciso, volume na medida e acabamento com navalha.",
    "Corte e barba": "Os dois serviços em uma visita, com atenção a cada detalhe.",
}

def photo(index, width):
    return f"https://images.unsplash.com/photo-{photos[index]}?auto=format&amp;fit=crop&amp;w={width}&amp;q=82"

cards = "".join(
    f"""<article><img src="{photo(index % len(photos), 720)}" alt="" loading="lazy"
    width="720" height="480"><div class="card-copy"><h3>{escape(service)}</h3>
    <p>{escape(details.get(service, ""))}</p></div></article>"""
    for index, service in enumerate(data["servicos"])
)
booking = (
    '<p class="preview-note">Agendamento disponível na versão da barbearia.</p>'
    if demo else f'<a class="button primary" href="https://wa.me/{phone}">Agendar pelo WhatsApp <span aria-hidden="true">↗</span></a>'
)
label = "<p>Demonstração fictícia · Fotos ilustrativas</p>" if demo else ""

page = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{description}">
<title>{name} · {city}</title>
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&amp;family=Playfair+Display:wght@600;700&amp;display=swap">
<style>
:root {{ color-scheme: dark; --ink:#181b15; --paper:#f2ecdf; --accent:#d6e49d; --muted:#bfc3b6; --rule:#ffffff29 }}
* {{ box-sizing:border-box }}
html {{ scroll-behavior:smooth }}
body {{ margin:0; background:var(--ink); color:var(--paper); font: 1rem/1.65 "DM Sans",system-ui,sans-serif }}
a {{ color:inherit; text-decoration:none }}
a:focus-visible {{ outline:2px solid currentColor; outline-offset:5px }}
.wrap {{ width:min(100% - 3rem, 76rem); margin-inline:auto }}
.top {{ border-bottom:1px solid var(--rule) }}
.top .wrap {{ min-height:5.25rem; display:flex; align-items:center; justify-content:space-between; gap:1.25rem }}
.brand {{ display:inline-flex; gap:.7rem; align-items:center; font-weight:700; line-height:1.1 }}
.mark {{ display:grid; place-items:center; width:2.5rem; aspect-ratio:1; color:var(--accent); border:1px solid #a9b376; border-radius:50%; font:700 1.1rem Georgia,serif }}
nav {{ display:flex; gap:clamp(.75rem,3vw,2rem); font-size:.9rem }}
nav a:hover, footer a:hover {{ text-decoration:underline }}
.hero {{ display:grid; grid-template-columns:1fr 1fr; gap:clamp(1.5rem,5vw,5rem); align-items:center; padding-block:clamp(2rem,5vw,5rem) }}
.hero img {{ width:100%; height:clamp(24rem,43vw,39rem); object-fit:cover; object-position:54% center; display:block; filter:saturate(.72) }}
.eyebrow {{ text-transform:uppercase; letter-spacing:.16em; font-size:.76rem; font-weight:700; color:var(--accent) }}
h1,h2 {{ font-family:"Playfair Display",Georgia,serif; font-weight:700; line-height:1.03; letter-spacing:-.045em; margin:.65rem 0 1.35rem }}
h1 {{ font-size:clamp(3.3rem,6.75vw,6.65rem) }}
h2 {{ font-size:clamp(2.6rem,5vw,4.4rem) }}
.hero-copy > p:not(.eyebrow) {{ color:var(--muted); max-width:28rem; margin-bottom:1.7rem }}
.button {{ min-height:3rem; padding:.7rem 1rem; display:inline-flex; align-items:center; justify-content:center; gap:1rem; font-weight:700; border:1px solid; }}
.primary {{ color:#1b2312; background:var(--accent); border-color:var(--accent) }}
.primary:hover {{ background:#e8f3bd }}
.services {{ background:var(--paper); color:var(--ink); padding-block:clamp(3rem,7vw,6.5rem) }}
.services .eyebrow {{ color:#526139 }}
.grid {{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:1.1rem; margin-top:2rem }}
article {{ border:1px solid #d5ccba }}
article img {{ width:100%; height:auto; aspect-ratio:3/2; object-fit:cover; display:block; filter:saturate(.7) }}
.card-copy {{ padding:1.1rem 1.3rem 1.35rem }}
h3 {{ margin:0; font:700 1.6rem/1.2 "Playfair Display",Georgia,serif }}
.card-copy p {{ margin:.45rem 0 0; color:#4e5146 }}
.visit {{ display:grid; grid-template-columns:1fr 1fr; gap:2rem; align-items:center; padding-block:clamp(3rem,7vw,6rem) }}
.visit-details {{ border-top:1px solid var(--rule); border-bottom:1px solid var(--rule); padding-block:1.1rem }}
.visit-details dt {{ color:var(--muted); font-size:.8rem }}
.visit-details dd {{ margin:0 0 .65rem; font-size:1.15rem }}
.preview-note {{ color:var(--muted); font-size:.9rem }}
footer {{ border-top:1px solid var(--rule); color:var(--muted); font-size:.85rem }}
footer .wrap {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:.5rem 2rem; padding-block:1.3rem }}
footer p {{ margin:0 }}
@media(max-width:700px) {{
  .wrap {{ width:calc(100% - 2.25rem) }}
  .top .wrap {{ min-height:4.5rem }}
  .hero,.visit {{ grid-template-columns:1fr }}
  .hero {{ gap:1.65rem }}
  .hero img {{ height:clamp(18rem,84vw,26rem) }}
  .grid {{ grid-template-columns:1fr }}
}}
@media(prefers-reduced-motion:reduce) {{ html {{ scroll-behavior:auto }} }}
</style>
</head>
<body>
<header class="top"><div class="wrap">
<a href="./" class="brand"><span class="mark" aria-hidden="true">LU</span><span>{name}</span></a>
<nav aria-label="Menu principal"><a href="#servicos">Serviços</a><a href="#visita">Visita</a></nav>
</div></header>
<main>
<section class="hero wrap" aria-labelledby="titulo">
<div class="hero-copy"><p class="eyebrow">Barbearia em {city}</p>
<h1 id="titulo">Corte preciso.<br>Estilo próprio.</h1>
<p>Do primeiro corte ao ajuste na barba, cuidado com os detalhes para você sair com um visual que combina com você.</p>
<a class="button primary" href="#servicos">Conhecer os serviços <span aria-hidden="true">↓</span></a>
</div>
<img src="{photo(0, 1400)}" width="1400" height="1200" fetchpriority="high" alt="Barbeiro usando uma máquina para finalizar o corte de um cliente">
</section>
<section id="servicos" class="services"><div class="wrap">
<p class="eyebrow">Menu da barbearia</p><h2>Cabelo e barba</h2>
<div class="grid">{cards}</div>
</div></section>
<section id="visita" class="visit wrap"><div>
<p class="eyebrow">Planeje sua visita</p><h2>Seu próximo corte.</h2>{booking}
</div><dl class="visit-details"><dt>Localização</dt><dd>{city}</dd>
<dt>Horário</dt><dd>{hours}</dd></dl></section>
</main>
<footer><div class="wrap"><a href="./">{name}</a>{label}</div></footer>
</body>
</html>
"""
output = root / "dist"
output.mkdir(exist_ok=True)
(output / "index.html").write_text(page, encoding="utf-8")
