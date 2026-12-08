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
    <p>{escape(details.get(service, ""))}</p><button class="service-action" type="button"
    data-book="{escape(service)}">Escolher {escape(service.lower())} <span aria-hidden="true">↗</span></button></div></article>"""
    for index, service in enumerate(data["servicos"])
)
options = "".join(
    f'<option value="{escape(service)}">{escape(service)}</option>'
    for service in data["servicos"]
)
booking = '<button class="button primary" type="button" data-book="">Agendar um horário <span aria-hidden="true">↗</span></button>'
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
.button, .service-action {{ cursor:pointer; font-family:inherit; transition:background .2s, color .2s, transform .2s }}
.button:hover, .service-action:hover {{ transform:translateY(-2px) }}
.hero-actions {{ display:flex; gap:1rem; flex-wrap:wrap; align-items:center }}
.hero-actions > a {{ text-decoration:underline; text-underline-offset:.25rem }}
article {{ overflow:hidden; transition:box-shadow .25s, transform .25s }}
article:hover, article:focus-within {{ transform:translateY(-5px); box-shadow:0 12px 26px #181b151d }}
article img {{ transition:filter .25s }}
article:hover img {{ filter:saturate(1) }}
.service-action {{ display:inline-flex; align-items:center; gap:.5rem; margin-top:1rem; padding:.5rem 0; border:0; border-bottom:1px solid #6b7453; color:#354325; background:transparent; font-size:.95rem; font-weight:700 }}
dialog {{ width:min(100% - 2rem, 31rem); max-height:calc(100% - 2rem); padding:clamp(1.2rem,5vw,2.25rem); color:var(--ink); background:var(--paper); border:0; border-radius:.5rem; color-scheme:light }}
dialog::backdrop {{ background:#11150dd0 }}
dialog[open] {{ animation:arrive .25s ease-out both }}
.dialog-header {{ display:flex; align-items:start; justify-content:space-between; gap:1rem; margin-bottom:1.2rem }}
.dialog-header h2 {{ font-size:2.55rem; margin:0 }}
.close {{ min-width:2.75rem; min-height:2.75rem; border:1px solid #9e9e86; color:inherit; background:none; cursor:pointer; font-size:1.6rem }}
.booking-form {{ display:grid; gap:1rem }}
.booking-form label {{ display:grid; gap:.25rem; font-weight:700 }}
.booking-form input, .booking-form select {{ width:100%; min-width:0; min-height:2.8rem; padding:.5rem .65rem; border:1px solid #9e9e86; background:#fffbf1; color:var(--ink); font:inherit }}
.fields {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:.75rem }}
.booking-note, #booking-result {{ margin:0; font-size:.9rem }}
#booking-result:not(:empty) {{ padding:.75rem; background:#e1eccf }}
@keyframes arrive {{ from {{ opacity:0; transform:translateY(14px) }} to {{ opacity:1; transform:translateY(0) }} }}
.hero-copy, .hero > img {{ animation:arrive .65s ease-out both }}
.hero > img {{ animation-delay:.1s }}
@supports (animation-timeline: view()) {{
  .grid article, .visit > div {{ animation:arrive linear both; animation-timeline:view(); animation-range:entry 0% entry 45% }}
}}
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
@media(prefers-reduced-motion:reduce) {{ html {{ scroll-behavior:auto }} *, *::before, *::after {{ animation:none !important; transition:none !important }} }}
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
<div class="hero-actions">{booking}<a href="#servicos">Ver serviços ↓</a></div>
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
<dialog id="booking" aria-labelledby="booking-title" data-demo="{str(demo).lower()}" data-phone="{escape(phone)}">
<div class="dialog-header"><h2 id="booking-title">Agendar horário</h2>
<button class="close" type="button" aria-label="Fechar agendamento">×</button></div>
<form class="booking-form">
<p class="booking-note">{'Agendamento de demonstração. Nenhuma reserva será enviada.' if demo else 'Escolha sua preferência e confirme a disponibilidade pelo WhatsApp.'}</p>
<label>Serviço <select name="service" required>{options}</select></label>
<div class="fields"><label>Data desejada <input name="date" type="date" required></label>
<label>Horário desejado <input name="time" type="time" required></label></div>
<button class="button primary" type="submit">{'Testar agendamento' if demo else 'Continuar no WhatsApp ↗'}</button>
<p id="booking-result" role="status"></p>
</form></dialog>
<footer><div class="wrap"><a href="./">{name}</a>{label}</div></footer>
<script>
const dialog = document.querySelector('#booking');
const form = dialog.querySelector('form');
const result = document.querySelector('#booking-result');
const service = form.elements.service;
const date = form.elements.date;
const time = form.elements.time;
for (const button of document.querySelectorAll('[data-book]')) {{
  button.addEventListener('click', () => {{
    form.reset();
    result.textContent = '';
    const today = new Date();
    today.setMinutes(today.getMinutes() - today.getTimezoneOffset());
    date.min = today.toISOString().slice(0, 10);
    if (button.dataset.book) service.value = button.dataset.book;
    dialog.showModal();
  }});
}}
dialog.querySelector('.close').addEventListener('click', () => dialog.close());
form.addEventListener('submit', (event) => {{
  event.preventDefault();
  const day = date.value.split('-').reverse().join('/');
  const details = service.value + ' em ' + day + ', às ' + time.value;
  if (dialog.dataset.demo === 'true') {{
    result.textContent = 'Simulação concluída: ' + details + '.';
    return;
  }}
  const message = 'Olá! Gostaria de verificar a disponibilidade para ' + details + '.';
  window.location.assign('https://wa.me/' + dialog.dataset.phone + '?text=' + encodeURIComponent(message));
}});
</script>
</body>
</html>
"""
output = root / "dist"
output.mkdir(exist_ok=True)
(output / "index.html").write_text(page, encoding="utf-8")

if demo:
    proposals = {
        "scobar": ("Scobar Barbearia", "Centro · Campinas, SP", "Clássico no corte.", "Urbano no estilo.", "#d8ae7c", "#211917"),
        "zero19": ("Barbearia Zero19", "Jardim Aurélia · Campinas, SP", "Seu corte.", "Seu horário.", "#b9d6ec", "#15202b"),
        "black-barba": ("Black Barba", "Jardim Proença · Campinas, SP", "Estilo em cada", "acabamento.", "#dbc391", "#1a1916"),
    }
    for slug, (business, neighborhood, first_line, second_line, accent, ink) in proposals.items():
        preview = page.replace(name, f"Projeto para {business}")
        preview = preview.replace(f'aria-hidden="true">LU</span>', 'aria-hidden="true">✦</span>')
        preview = preview.replace(f"Barbearia em {city}", f"Proposta independente · {neighborhood}")
        preview = preview.replace("Corte preciso.<br>Estilo próprio.", f"{first_line}<br>{second_line}")
        preview = preview.replace(f"<dd>{city}</dd>", f"<dd>{neighborhood}</dd>")
        preview = preview.replace(f"<dd>{hours}</dd>", "<dd>A confirmar com o estabelecimento</dd>")
        preview = preview.replace("Demonstração fictícia · Fotos ilustrativas", "Proposta independente · Fotos e serviços ilustrativos")
        preview = preview.replace("--ink:#181b15", f"--ink:{ink}").replace("--accent:#d6e49d", f"--accent:{accent}")
        destination = output / slug
        destination.mkdir(exist_ok=True)
        (destination / "index.html").write_text(preview, encoding="utf-8")
