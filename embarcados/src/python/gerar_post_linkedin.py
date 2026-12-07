#!/usr/bin/env python3
"""Gera figuras SVG e um painel HTML com dados auditados do MotorSound.

Uso:
  python gerar_post_linkedin.py --aud-json ../../embarcados/paper/numeros_aud.json \
      --main-json ../../embarcados/paper/numeros.json --out-dir saida

O script usa apenas a biblioteca padrão do Python. SVGs podem ser abertos no
navegador ou convertidos para PNG em um editor vetorial antes da publicação.
"""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

BG = "#0B1220"
PANEL = "#111C2E"
GRID = "#26364D"
TEXT = "#EAF1F8"
MUTED = "#9BAEC3"
CYAN = "#37C8D0"
BLUE = "#6C8CFF"
AMBER = "#FFBD59"
RED = "#FF7373"
GREEN = "#57D19A"
FONT = "Inter, Segoe UI, Arial, sans-serif"


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def metric(doc: dict, key: str, default=None):
    value = doc.get("numeros", doc).get(key, default)
    if isinstance(value, dict):
        return value.get("valor", default)
    return value


def txt(x, y, value, size=24, color=TEXT, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{FONT}" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">'
            f'{html.escape(str(value))}</text>')


def rect(x, y, w, h, fill=PANEL, rx=22, stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'


def base(title, subtitle, tag="MOTORSOUND • DADOS → DECISÃO"):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1350" viewBox="0 0 1200 1350">',
            f'<rect width="1200" height="1350" fill="{BG}"/>',
            txt(72, 82, tag, 20, CYAN, 700),
            txt(72, 166, title, 54, TEXT, 750),
            txt(72, 214, subtitle, 25, MUTED, 400)]


def finish(parts, footer="Demonstração de pesquisa • não é um diagnóstico industrial validado"):
    parts += [txt(72, 1290, footer, 17, MUTED), "</svg>"]
    return "\n".join(parts)


def flow_svg():
    p = base("Como dados viram decisão?", "Uma cadeia de análise acústica para apoiar a manutenção baseada em condição.")
    labels = [
        ("01", "ÁUDIO", "Som do motor", "microfone / gravação", CYAN),
        ("02", "CARACTERÍSTICAS", "Sinais resumidos", "13 atributos acústicos", BLUE),
        ("03", "AVALIAÇÃO", "Teste do modelo", "separação por motor", AMBER),
        ("04", "ALERTA", "Evidência + limite", "revisão humana", RED),
        ("05", "PAINEL", "Ação informada", "priorizar inspeção", GREEN),
    ]
    y0, h, gap, x, w = 290, 150, 24, 72, 1056
    for i, (n, label, title, desc, color) in enumerate(labels):
        y = y0 + i * (h + gap)
        p.append(rect(x, y, w, h, PANEL, 20, GRID))
        p.append(f'<circle cx="{x+56}" cy="{y+75}" r="29" fill="{color}" opacity=".18"/>')
        p.append(txt(x+56, y+83, n, 21, color, 700, "middle"))
        p.append(txt(x+112, y+46, label, 16, color, 700))
        p.append(txt(x+112, y+83, title, 27, TEXT, 700))
        p.append(txt(x+112, y+119, desc, 19, MUTED))
        if i < len(labels)-1:
            p.append(f'<path d="M600 {y+h+3} v18" stroke="{GRID}" stroke-width="4"/>')
            p.append(f'<path d="M592 {y+h+14} l8 9 8-9" fill="none" stroke="{CYAN}" stroke-width="3"/>')
    y = 1160
    p.append(rect(72, y, 1056, 82, "#172A3B", 18, "#2E5260"))
    p.append(txt(100, y+34, "Aplicação potencial", 18, CYAN, 700))
    p.append(txt(100, y+64, "motores, bombas e ventiladores em fábricas ou propriedades rurais", 21, TEXT, 500))
    return finish(p)


def validation_svg(aud):
    d_file = float(metric(aud, "audMotorBalDecFileHP", .752922))
    d_motor = float(metric(aud, "audMotorBalDecMotorHP", .684740))
    c_file = float(metric(aud, "audMotorBalClsFileHP", .971753))
    c_motor = float(metric(aud, "audMotorBalClsMotorHP", .920130))
    drop = float(metric(aud, "audMotorDropDecHP", d_file-d_motor))
    lo = float(metric(aud, "audMotorDropDecHPLo", .031494))
    hi = float(metric(aud, "audMotorDropDecHPHi", .115584))
    p = base("O teste muda a decisão", "Acurácia balanceada em gravações conhecidas vs. motores não vistos.")
    p.append(rect(72, 275, 1056, 572, PANEL, 24, GRID))
    chart_x, chart_y, chart_w = 280, 350, 760
    for tick in (0, .25, .5, .75, 1.0):
        xx = chart_x + tick * chart_w
        p.append(f'<path d="M{xx} {chart_y} v400" stroke="{GRID}" stroke-width="1"/>')
        p.append(txt(xx, chart_y+430, f"{tick:.0%}", 17, MUTED, 400, "middle"))
    rows = [("P11 • arquivo", d_file, BLUE, 430), ("P11 • motor", d_motor, CYAN, 510),
            ("Clássico • arquivo", c_file, "#8F9BB3", 650), ("Clássico • motor", c_motor, "#C4CFDF", 730)]
    for label, value, color, yy in rows:
        p.append(txt(250, yy+8, label, 19, TEXT, 550, "end"))
        p.append(rect(chart_x, yy-23, chart_w, 28, "#1A2A3D", 8))
        p.append(rect(chart_x, yy-23, chart_w*value, 28, color, 8))
        p.append(txt(chart_x+chart_w*value+12, yy, f"{value:.1%}", 19, color, 700))
    p.append(txt(96, 312, "Healthy + Propeller • mesmo subconjunto • motores M1–M3", 17, MUTED))
    p.append(rect(72, 900, 1056, 260, "#172A3B", 22, "#314963"))
    fmt = lambda v: f"{v*100:.1f}".replace(".", ",")
    p.append(txt(110, 965, f"−{fmt(drop)} p.p.", 49, AMBER, 750))
    p.append(txt(360, 948, "queda do P11 ao separar por motor", 25, TEXT, 650))
    p.append(txt(360, 990, f"IC 95% pareado: {fmt(lo)} a {fmt(hi)} p.p.", 20, MUTED))
    p.append(txt(110, 1055, "LEITURA", 16, CYAN, 700))
    p.append(txt(110, 1090, "O resultado sugere sensibilidade à identidade do motor.", 21, TEXT, 500))
    p.append(txt(110, 1124, "Antes de automatizar, validar em motores, sessões e condições independentes.", 18, MUTED))
    return finish(p, "Fonte: numeros_aud.json • bootstrap pareado por gravação • experimento de bancada")


def device_svg(main):
    rtf = float(metric(main, "VChipRtfBldc", 2.6475))
    pool = float(metric(main, "VChipPoolB", 314944)) / 1024
    pct = float(metric(main, "VChipWsPoolPct", 96.3054))
    p = base("O algoritmo cabe no dispositivo?", "Confiabilidade também depende de memória e tempo de resposta.")
    p.append(rect(72, 280, 1056, 400, PANEL, 24, GRID))
    p.append(txt(110, 340, "TEMPO DE PROCESSAMENTO • JANELA DE 1 SEGUNDO", 17, CYAN, 700))
    left, top, width = 120, 470, 900
    p.append(f'<path d="M{left} {top} H{left+width}" stroke="{GRID}" stroke-width="18" stroke-linecap="round"/>')
    p.append(f'<path d="M{left} {top} H{left+width/3}" stroke="{GREEN}" stroke-width="18" stroke-linecap="round"/>')
    p.append(f'<path d="M{left+width/3} {top} H{left+width}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>')
    p.append(txt(left, top-30, "1× = tempo real", 18, GREEN, 600))
    p.append(txt(left+width, top-30, f"medido: {rtf:.2f}×", 20, RED, 700, "end"))
    p.append(txt(left, top+57, "Em ESP32 específico, sem PSRAM: uma janela de 1 s levou ~2,65 s.", 21, TEXT, 500))
    p.append(txt(left, top+94, "Resultado útil para orientar otimização/seleção do hardware; não representa todo ESP32.", 18, MUTED))
    p.append(rect(72, 730, 500, 350, PANEL, 22, GRID))
    p.append(txt(108, 795, "MEMÓRIA DO MODELO", 17, CYAN, 700))
    p.append(txt(108, 885, f"{pool:.1f} KiB", 48, TEXT, 750))
    p.append(txt(108, 930, "pool medido no firmware", 20, MUTED))
    p.append(rect(108, 978, 420, 22, "#26364D", 11))
    p.append(rect(108, 978, 420*pct/100, 22, AMBER, 11))
    p.append(txt(108, 1035, f"{pct:.1f}% da arena reportada", 19, AMBER, 650))
    p.append(rect(600, 730, 528, 350, "#172A3B", 22, "#314963"))
    p.append(txt(638, 795, "O QUE FAZER COM ESSE DADO?", 17, CYAN, 700))
    for i, line in enumerate(["• reduzir custo computacional", "• comparar placas e conectividade", "• decidir processamento local ou gateway", "• medir latência e energia no cenário real"]):
        p.append(txt(638, 860+i*48, line, 19, TEXT, 500))
    p.append(txt(72, 1150, "Decisão de engenharia: escolher hardware e arquitetura a partir de requisitos mensurados.", 20, TEXT, 550))
    return finish(p, "Fonte: numeros.json • firmware p11_c_lowmem • medição em placa física")


def create_dashboard(paths):
    cards = []
    for title, path in paths:
        svg = path.read_text(encoding="utf-8")
        cards.append(f'<section><h2>{html.escape(title)}</h2>{svg}</section>')
    return """<!doctype html><html lang="pt-br"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>MotorSound | Dados para decisão</title>
<style>body{margin:0;background:#07101d;color:#eaf1f8;font:16px Inter,Segoe UI,Arial,sans-serif}main{max-width:1050px;margin:auto;padding:32px}h1{font-size:34px}h2{font-size:21px;color:#37c8d0}section{margin:30px 0;padding:20px;background:#0b1220;border:1px solid #26364d;border-radius:18px}svg{width:100%;height:auto;border-radius:14px}</style>
<main><h1>MotorSound • Como dados de operação viram indicadores para uma decisão?</h1><p>Pipeline, validação e restrições de execução em uma visão única.</p>""" + "".join(cards) + "</main></html>"


def generate_pngs(aud, main_data, out_dir):
    """Gera PNGs para upload; Pillow é opcional (SVGs sempre são gerados)."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow não está instalado; PNGs ignorados (SVGs foram gerados).")
        return
    try:
        regular = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 22)
        small = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 17)
        titlefont = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 49)
        bold = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 23)
        number = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 58)
    except OSError:
        regular = small = titlefont = bold = number = ImageFont.load_default()

    def new(title, subtitle):
        im = Image.new("RGB", (1200, 1350), BG)
        dr = ImageDraw.Draw(im)
        dr.text((72, 42), "MOTORSOUND • DADOS → DECISÃO", fill=CYAN, font=small)
        dr.text((72, 106), title, fill=TEXT, font=titlefont)
        dr.text((72, 180), subtitle, fill=MUTED, font=regular)
        return im, dr

    def footer(dr, value="Demonstração de pesquisa • não é diagnóstico industrial validado"):
        dr.text((72, 1295), value, fill=MUTED, font=small)

    # 1. Cadeia de dados até a decisão
    im, dr = new("Como dados viram decisão?", "Da captura acústica a uma inspeção priorizada por evidências.")
    steps = [("01  ÁUDIO", "Som do motor", "Microfone ou gravação", CYAN),
             ("02  CARACTERÍSTICAS", "Sinais resumidos", "13 atributos acústicos", BLUE),
             ("03  AVALIAÇÃO", "Teste do modelo", "Separação por motor", AMBER),
             ("04  ALERTA", "Evidência + limite", "Revisão humana", RED),
             ("05  PAINEL", "Ação informada", "Priorizar inspeção", GREEN)]
    y = 270
    for idx, (label, head, detail, color) in enumerate(steps):
        dr.rounded_rectangle((72, y, 1128, y+150), radius=20, fill=PANEL, outline=GRID, width=2)
        dr.ellipse((99, y+47, 155, y+103), fill=color)
        dr.text((178, y+27), label, fill=color, font=small)
        dr.text((178, y+56), head, fill=TEXT, font=bold)
        dr.text((178, y+100), detail, fill=MUTED, font=regular)
        if idx < 4:
            dr.line((600, y+151, 600, y+170), fill=CYAN, width=4)
        y += 174
    dr.rounded_rectangle((72, 1150, 1128, 1238), radius=18, fill="#172A3B", outline="#2E5260", width=2)
    dr.text((100, 1164), "Aplicação potencial", fill=CYAN, font=bold)
    dr.text((100, 1198), "Motores, bombas e ventiladores em fábricas ou propriedades rurais", fill=TEXT, font=regular)
    footer(dr)
    im.save(out_dir / "01-pipeline-dados-decisao.png", optimize=True)

    # 2. Comparação file-holdout versus motor-holdout
    im, dr = new("O teste muda a decisão", "Acurácia balanceada • Healthy + Propeller • motores M1–M3")
    dr.rounded_rectangle((72, 275, 1128, 825), radius=24, fill=PANEL, outline=GRID, width=2)
    x0, width = 330, 720
    for tick in (0, .25, .5, .75, 1):
        x = x0 + int(width*tick)
        dr.line((x, 360, x, 745), fill=GRID, width=1)
        dr.text((x, 770), f"{tick:.0%}", fill=MUTED, font=small, anchor="mm")
    rows = [("P11 • arquivo", float(metric(aud,"audMotorBalDecFileHP",.752922)), BLUE),
            ("P11 • motor", float(metric(aud,"audMotorBalDecMotorHP",.684740)), CYAN),
            ("Clássico • arquivo", float(metric(aud,"audMotorBalClsFileHP",.971753)), "#8F9BB3"),
            ("Clássico • motor", float(metric(aud,"audMotorBalClsMotorHP",.920130)), "#C4CFDF")]
    for i, (label, value, color) in enumerate(rows):
        y = 425 + i*82
        dr.text((305, y+4), label, fill=TEXT, font=small, anchor="rm")
        dr.rounded_rectangle((x0, y-15, x0+width, y+15), radius=8, fill="#1A2A3D")
        dr.rounded_rectangle((x0, y-15, x0+int(width*value), y+15), radius=8, fill=color)
        dr.text((x0+int(width*value)+12, y+2), f"{value:.1%}", fill=color, font=small)
    drop = float(metric(aud, "audMotorDropDecHP", .0681818))
    lo = float(metric(aud, "audMotorDropDecHPLo", .031494))
    hi = float(metric(aud, "audMotorDropDecHPHi", .115584))
    dr.rounded_rectangle((72, 870, 1128, 1158), radius=22, fill="#172A3B", outline="#314963", width=2)
    fmt = lambda v: f"{v*100:.1f}".replace(".", ",")
    dr.text((110, 900), f"−{fmt(drop)} p.p.", fill=AMBER, font=number)
    dr.text((370, 920), "queda do P11 ao separar por motor", fill=TEXT, font=bold)
    dr.text((370, 965), f"IC 95% pareado: {fmt(lo)} a {fmt(hi)} p.p.", fill=MUTED, font=regular)
    dr.text((110, 1045), "LEITURA", fill=CYAN, font=small)
    dr.text((110, 1080), "O resultado sugere sensibilidade à identidade do motor.", fill=TEXT, font=regular)
    dr.text((110, 1120), "Validar em motores e condições independentes antes de automatizar.", fill=MUTED, font=small)
    footer(dr, "Fonte: numeros_aud.json • bootstrap pareado por gravação • bancada")
    im.save(out_dir / "02-validacao-por-motor.png", optimize=True)

    # 3. Tempo e memória no hardware embarcado
    im, dr = new("O algoritmo cabe no dispositivo?", "Uma decisão de engenharia também depende de tempo e memória.")
    rtf = float(metric(main_data, "VChipRtfBldc", 2.6475))
    pool = float(metric(main_data, "VChipPoolB", 314944))/1024
    pct = float(metric(main_data, "VChipWsPoolPct", 96.3054))
    dr.rounded_rectangle((72, 280, 1128, 680), radius=24, fill=PANEL, outline=GRID, width=2)
    dr.text((110, 325), "TEMPO POR JANELA DE 1 SEGUNDO", fill=CYAN, font=small)
    dr.text((110, 390), f"{rtf:.2f}×", fill=RED, font=number)
    dr.text((110, 475), "tempo real nesta placa ESP32", fill=TEXT, font=bold)
    dr.text((110, 525), "Uma janela de áudio de 1 s levou cerca de 2,65 s.", fill=MUTED, font=regular)
    dr.rounded_rectangle((110, 595, 1025, 621), radius=12, fill="#26364D")
    dr.rounded_rectangle((110, 595, 110+int(915/min(rtf,3)), 621), radius=12, fill=RED)
    dr.text((110, 640), "1× = acompanhar o tempo real", fill=GREEN, font=small)
    dr.rounded_rectangle((72, 730, 572, 1075), radius=22, fill=PANEL, outline=GRID, width=2)
    dr.text((108, 775), "POOL DE MEMÓRIA", fill=CYAN, font=small)
    dr.text((108, 835), f"{pool:.1f} KiB", fill=TEXT, font=number)
    dr.text((108, 910), "ocupação reportada", fill=MUTED, font=regular)
    dr.rounded_rectangle((108, 975, 530, 1000), radius=12, fill="#26364D")
    dr.rounded_rectangle((108, 975, 108+int(422*pct/100), 1000), radius=12, fill=AMBER)
    dr.text((108, 1020), f"{pct:.1f}% da arena", fill=AMBER, font=small)
    dr.rounded_rectangle((600, 730, 1128, 1075), radius=22, fill="#172A3B", outline="#314963", width=2)
    dr.text((638, 775), "POSSÍVEIS DECISÕES", fill=CYAN, font=small)
    for i, line in enumerate(["• Otimizar custo computacional", "• Comparar placas e conectividade", "• Escolher edge ou gateway", "• Medir latência e energia no campo"]):
        dr.text((638, 845+i*48), line, fill=TEXT, font=regular)
    footer(dr, "Fonte: numeros.json • firmware p11_c_lowmem • placa específica, sem PSRAM")
    im.save(out_dir / "03-limites-no-esp32.png", optimize=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--aud-json", type=Path, help="JSON de auditoria numeros_aud.json")
    ap.add_argument("--main-json", type=Path, help="JSON principal numeros.json")
    ap.add_argument("--out-dir", type=Path, help="pasta de saída; padrão: embarcados/results/linkedin")
    args = ap.parse_args()
    here = Path(__file__).resolve()
    project_root = here.parents[2] if len(here.parents) > 2 and here.parents[2].name == "embarcados" else None
    default_aud = project_root / "paper" / "numeros_aud.json" if project_root else None
    default_main = project_root / "paper" / "numeros.json" if project_root else None
    aud_path = args.aud_json or (default_aud if default_aud and default_aud.exists() else None)
    main_path = args.main_json or (default_main if default_main and default_main.exists() else None)
    # Valores de demonstração coincidem com o snapshot público auditado do projeto.
    aud = read_json(aud_path) if aud_path else {
        "audMotorBalDecFileHP": .7529220779, "audMotorBalDecMotorHP": .6847402597,
        "audMotorBalClsFileHP": .9717532468, "audMotorBalClsMotorHP": .9201298701,
        "audMotorDropDecHP": .0681818182, "audMotorDropDecHPLo": .0314935065,
        "audMotorDropDecHPHi": .1155844156}
    main_data = read_json(main_path) if main_path else {
        "VChipRtfBldc": 2.6475015, "VChipPoolB": 314944, "VChipWsPoolPct": 96.3054}
    out_dir = args.out_dir or (project_root / "results" / "linkedin" if project_root else Path("saida-linkedin"))
    out_dir.mkdir(parents=True, exist_ok=True)
    figures = [("01-pipeline-dados-decisao.svg", flow_svg()),
               ("02-validacao-por-motor.svg", validation_svg(aud)),
               ("03-limites-no-esp32.svg", device_svg(main_data))]
    paths = []
    for filename, svg in figures:
        path = out_dir / filename
        path.write_text(svg, encoding="utf-8")
        paths.append((filename.replace(".svg", "").replace("-", " ").title(), path))
    dashboard = out_dir / "painel-motorsound.html"
    dashboard.write_text(create_dashboard(paths), encoding="utf-8")
    generate_pngs(aud, main_data, out_dir)
    print("Arquivos gerados:")
    for _, path in paths:
        print(path.resolve())
    print(dashboard.resolve())


if __name__ == "__main__":
    main()

