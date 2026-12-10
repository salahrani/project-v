import os
import subprocess
import gradio as gr

# التأكد من ترجمة كود C++ تلقائياً عند التشغيل
if not os.path.exists('converter'):
    os.system('g++ converter.cpp -o converter')

custom_css = """
:root, .dark, body, .gradio-container { 
    --body-background-fill: #f4f7fb !important;
    --background-fill-primary: #ffffff !important;
    --background-fill-secondary: #f8fafc !important;
    --block-background-fill: #ffffff !important;
    --block-label-text-color: #1e3a8a !important;
    --input-background-fill: #ffffff !important;
    --input-border-color: #93c5fd !important;
    --body-text-color: #0f172a !important;
    background-color: #f4f7fb !important;
    color: #0f172a !important;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important;
    max-width: 1020px !important;
    margin: auto !important;
}
.pro-header {
    background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%);
    border-radius: 16px;
    padding: 24px 20px;
    text-align: center;
    margin-bottom: 18px;
    box-shadow: 0 10px 25px -5px rgba(37, 99, 235, 0.25);
}
.pro-header h1 { color: #ffffff !important; font-size: 30px !important; font-weight: 800 !important; margin: 0 0 6px 0 !important; }
.pro-header p { color: #dbeafe !important; font-size: 14px !important; margin: 0 !important; }
.control-bar { border: 1.5px solid #bfdbfe !important; border-top: 4px solid #2563eb !important; border-radius: 16px !important; padding: 22px 20px !important; margin-bottom: 18px !important; box-shadow: 0 6px 20px rgba(37, 99, 235, 0.08) !important; background: #ffffff !important; }
.clean-field { background: #ffffff !important; border: none !important; padding: 0 !important; }
.clean-field label span { color: #0f172a !important; font-weight: 800 !important; font-size: 14.5px !important; text-align: right !important; display: block !important; margin-bottom: 8px !important; }
.clean-field input[type="text"] { background: #ffffff !important; border: 2px solid #93c5fd !important; color: #0f172a !important; font-family: 'Consolas', monospace !important; font-size: 18px !important; font-weight: 800 !important; text-align: center !important; border-radius: 10px !important; height: 48px !important; }
.clean-field .wrap, .clean-field .wrap-inner, .clean-field [role="listbox"] { background: #ffffff !important; border: 2px solid #93c5fd !important; border-radius: 10px !important; min-height: 48px !important; color: #0f172a !important; }
.hero-equation-box { background: #ffffff; border: 1.5px solid #bfdbfe; border-radius: 16px; padding: 24px 16px; text-align: center; margin-bottom: 18px; box-shadow: 0 6px 20px rgba(37, 99, 235, 0.06); }
.hero-label { color: #475569; font-size: 13.5px; font-weight: 700; margin-bottom: 10px; }
.hero-math { font-family: 'Consolas', monospace; font-size: 30px; font-weight: 800; direction: ltr; }
.hero-src { color: #0f172a; }
.hero-sub-src { color: #475569; font-size: 16px; vertical-align: sub; }
.hero-eq { color: #64748b; margin: 0 14px; }
.hero-dst { color: #2563eb; }
.hero-sub-dst { color: #2563eb; font-size: 16px; vertical-align: sub; }
.cards-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 18px; direction: ltr; }
.base-card { background: #ffffff; border: 1.5px solid #e2e8f0; border-radius: 14px; padding: 18px 20px; box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03); }
.base-card.active-card { background: linear-gradient(180deg, #eff6ff 0%, #ffffff 100%); border: 2px solid #2563eb; box-shadow: 0 8px 20px rgba(37, 99, 235, 0.14); }
.card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
.base-pill { background: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; padding: 3px 10px; border-radius: 6px; font-size: 11px; font-weight: 700; font-family: 'Consolas', monospace; }
.active-card .base-pill { background: #2563eb; color: #ffffff; border-color: #1d4ed8; }
.base-name { color: #475569; font-size: 12px; font-weight: 800; letter-spacing: 0.8px; }
.active-card .base-name { color: #1e3a8a; }
.card-value { font-family: 'Consolas', monospace; font-size: 24px; font-weight: 800; color: #0f172a; word-break: break-all; }
.active-card .card-value { color: #2563eb; }
.steps-accordion { background: #ffffff !important; border: 1.5px solid #bfdbfe !important; border-radius: 14px !important; direction: rtl !important; }
.steps-accordion button span { font-weight: 800 !important; font-size: 15px !important; color: #1e3a8a !important; }
.steps-body, .steps-body * { direction: ltr !important; text-align: left !important; font-family: 'Consolas', monospace !important; color: #000000 !important; }
.step-block { background: #f8fafc !important; border: 1px solid #cbd5e1 !important; border-left: 4px solid #2563eb !important; padding: 16px 18px !important; border-radius: 10px !important; margin-bottom: 10px !important; line-height: 1.85 !important; font-size: 15px !important; font-weight: 600 !important; }
.step-heading { color: #1d4ed8 !important; font-weight: 800 !important; font-size: 16px !important; margin-bottom: 8px !important; }
.step-final { color: #1d4ed8 !important; font-weight: 800 !important; font-size: 15.5px !important; }
"""

def live_convert(num_str, from_sys, to_sys):
    num_str = num_str.strip().upper()
    base_map = {
        "Decimal (Base 10)": "10",
        "Binary (Base 2)": "2",
        "Octal (Base 8)": "8",
        "Hexadecimal (Base 16)": "16"
    }
    b1 = base_map[from_sys]
    b2 = base_map[to_sys]
    if not num_str:
        empty_hero = '<div class="hero-equation-box"><div class="hero-label">النتيجة النهائية للتحويل المختار</div><div class="hero-math" style="color:#94a3b8;">أدخل رقماً للبدء...</div></div>'
        return empty_hero, build_cards("—", "—", "—", "—", b2), "<div class='steps-body'>بانتظار إدخال رقم...</div>"
    proc = subprocess.run(["./converter", num_str, b1, b2], capture_output=True, text=True)
    out = proc.stdout.strip()
    if out == "ERROR" or not out:
        err_hero = f'<div class="hero-equation-box" style="border-color:#ef4444; background:#fef2f2;"><div class="hero-label" style="color:#dc2626;">⚠️ خطأ في الإدخال</div><div class="hero-math" style="color:#dc2626; font-size:20px;">الرقم ({num_str}) غير صالح لنظام {from_sys}</div></div>'
        return err_hero, build_cards("ERR", "ERR", "ERR", "ERR", b2), "<div class='steps-body' style='color:#dc2626 !important;'>Invalid digits for selected base.</div>"
    dec_res, bin_res, oct_res, hex_res, target_res, s1_int, s1_frac, s2_int, s2_frac = out.split("###")
    hero_html = f'<div class="hero-equation-box"><div class="hero-label">النتيجة النهائية للتحويل المختار</div><div class="hero-math"><span class="hero-src">({num_str})</span><span class="hero-sub-src">{b1}</span><span class="hero-eq">=</span><span class="hero-dst">({target_res})</span><span class="hero-sub-dst">{b2}</span></div></div>'
    cards_html = build_cards(dec_res, bin_res, oct_res, hex_res, b2)
    steps_parts = []
    if b1 != "10":
        frac_txt = f"<br><b>Fraction Part:</b> {s1_frac}" if s1_frac else ""
        steps_parts.append(f'<div class="step-block"><div class="step-heading">Step 1: Convert {from_sys} ➔ Decimal (Base 10)</div><b>Integer Part:</b> {s1_int}{frac_txt}<br><br><span class="step-final">Decimal Value = {dec_res}</span></div>')
    if b2 != "10":
        step_title = "Step 2" if b1 != "10" else "Step 1"
        div_lines = "<br>".join([x for x in s2_int.split(";;") if x.strip()])
        mul_lines = "<br>".join([x for x in s2_frac.split(";;") if x.strip()])
        frac_block = f"<br><br><b>Fraction Part (Repeated Multiplication):</b><br>{mul_lines}" if mul_lines else ""
        steps_parts.append(f'<div class="step-block"><div class="step-heading">{step_title}: Convert Decimal ({dec_res}) ➔ {to_sys}</div><b>Integer Part (Repeated Division):</b><br>{div_lines}{frac_block}<br><br><span class="step-final">Final Result = {target_res}</span></div>')
    if not steps_parts:
        steps_parts.append(f'<div class="step-block">Source and target bases are identical ({from_sys}). Result = <b>{num_str}</b></div>')
    return hero_html, cards_html, f'<div class="steps-body">{"".join(steps_parts)}</div>'

def build_cards(dec_v, bin_v, oct_v, hex_v, active_base):
    c8 = "base-card active-card" if active_base == "8" else "base-card"
    c2 = "base-card active-card" if active_base == "2" else "base-card"
    c16 = "base-card active-card" if active_base == "16" else "base-card"
    c10 = "base-card active-card" if active_base == "10" else "base-card"
    return f"""<div class="cards-grid">
<div class="{c8}">
<div class="card-header"><span class="base-pill">BASE 8</span><span class="base-name">OCTAL</span></div>
<div class="card-value">{oct_v}</div>
</div>
<div class="{c2}">
<div class="card-header"><span class="base-pill">BASE 2</span><span class="base-name">BINARY</span></div>
<div class="card-value">{bin_v}</div>
</div>
<div class="{c16}">
<div class="card-header"><span class="base-pill">BASE 16</span><span class="base-name">HEXADECIMAL</span></div>
<div class="card-value">{hex_v}</div>
</div>
<div class="{c10}">
<div class="card-header"><span class="base-pill">BASE 10</span><span class="base-name">DECIMAL</span></div>
<div class="card-value">{dec_v}</div>
</div>
</div>"""

with gr.Blocks() as demo:
    gr.HTML("""<div class="pro-header"><h1>NUMBER SYSTEM CONVERTER</h1><p>مشروع مادة Introduction to Computer Science — محرك المعالجة بلغة C++</p></div>""")
    with gr.Row(elem_classes="control-bar"):
        to_base = gr.Dropdown(choices=["Decimal (Base 10)", "Binary (Base 2)", "Octal (Base 8)", "Hexadecimal (Base 16)"], value="Binary (Base 2)", label="إلى النظام (To Base)", elem_classes="clean-field", scale=4)
        input_num = gr.Textbox(value="25.625", label="الرقم (Input Number)", placeholder="25.625", elem_classes="clean-field", scale=3)
        from_base = gr.Dropdown(choices=["Decimal (Base 10)", "Binary (Base 2)", "Octal (Base 8)", "Hexadecimal (Base 16)"], value="Decimal (Base 10)", label="من النظام (From Base)", elem_classes="clean-field", scale=4)
    hero_out = gr.HTML()
    cards_out = gr.HTML()
    with gr.Accordion("📐 عرض خطوات التحويل الرياضية (اضغط هنا للتفاصيل)", open=False, elem_classes="steps-accordion"):
        steps_out = gr.HTML()
    for trigger in [input_num.change, from_base.change, to_base.change, demo.load]:
        trigger(fn=live_convert, inputs=[input_num, from_base, to_base], outputs=[hero_out, cards_out, steps_out])

demo.launch(share=True, css=custom_css)
