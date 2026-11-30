import flet as ft
import math
import warnings
warnings.filterwarnings('ignore', category=DeprecationWarning)
from typing import Any
import io
import base64
import matplotlib.pyplot as plt
plt.rcParams['mathtext.fontset'] = 'cm'

# Importaciones lógicas
from modules.CalcularConRazonesT import calcular_triangulo, generar_figura_trigonometria, generar_imagen_lados, generar_imagen_razones
import modules.CalcularFiguraG as cp
from modules.CalcularFiguraG import generar_figura_geometria, generar_procedimiento_geometria_imagen
from modules.CalcularLaPendiente import calcular_pendiente, generar_figura_pendiente, generar_procedimiento_pendiente_imagen
from modules.CalcularIntegral import calcular_integral_definida, generar_figura_integral, generar_procedimiento_integral_imagen
from modules.CalcularIntegralPorPartes import calcular_integral_por_partes, generar_procedimiento_partes_imagen, generar_resultado_partes_imagen, generar_grafica_partes
from modules.CalcularFraccionesParciales import calcular_fracciones_parciales, generar_procedimiento_fracciones_imagen, generar_resultado_fracciones_imagen, generar_figura_fracciones
def main(page: ft.Page):
    page.title = "Suite Matemática"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#F8FAFC"
    page.window.width = 1350
    page.window.height = 900
    page.padding = 0

    integral_steps_data = []
    trig_steps_data = []
    geo_steps_data = []
    pend_steps_data = []

    responsive_cards = []
    responsive_charts = []
    responsive_titles = []

    def panel(content, **kwargs):
        c = ft.Container(content=content, **panel_style, **kwargs)
        responsive_cards.append(c)
        return c

    def dialog_width(max_w=550):
        w = page.width or (max_w + 64)
        return min(max_w, max(260, int(w - 48)))

    def dialog_height(max_h=500):
        h = page.height or (max_h + 160)
        return min(max_h, max(240, int(h - 160)))

    def format_val(v):
        if v is None: return "N/A"
        if isinstance(v, str): return v
        if int(v) == v: return str(int(v))
        return f"{v:.2f}"

    input_style = {
        "border_radius": 8, 
        "border_width": 1, 
        "height": 45,
        "bgcolor": "#FFFFFF",
        "border_color": "#CBD5E1",
        "color": "#1E293B",
        "content_padding": 12,
        "cursor_color": ft.Colors.BLUE_500
    }
    
    panel_style = {
        "bgcolor": ft.Colors.WHITE,
        "border_radius": 16,
        "padding": 30,
        "border": ft.Border.all(1, "#E2E8F0"),
        "shadow": ft.BoxShadow(
            spread_radius=0, blur_radius=15, 
            color=ft.Colors.with_opacity(0.04, ft.Colors.BLACK),
            offset=ft.Offset(0, 4)
        )
    }

    def page_header(title, subtitle, icon_name, color):
        title_txt = ft.Text(title, size=32, weight=ft.FontWeight.W_800, color="#0F172A", expand=True)
        responsive_titles.append(title_txt)
        return ft.Column([
            ft.Row([
                ft.Icon(icon_name, size=32, color=color),
                title_txt,
            ], alignment=ft.MainAxisAlignment.START, spacing=12),
            ft.Text(subtitle, color="#64748B", size=15),
            ft.Divider(height=30, color="transparent")
        ], spacing=5)

    def section_title(text, color="#0F172A"):
        return ft.Column([
            ft.Text(text, weight=ft.FontWeight.BOLD, color=color, size=14),
            ft.Divider(color="#F1F5F9", height=15)
        ], spacing=2)

    def format_math_expression(expr_str):
        import re
        s = str(expr_str)
        s = re.sub(r'(\d+)\*(x|[a-zA-Z\(])', r'\1\2', s)
        s = s.replace('**2', '²').replace('**3', '³').replace('**4', '⁴').replace('**5', '⁵')
        s = s.replace('**', '^')
        s = s.replace('*', ' · ')
        s = s.replace('pi', 'π')
        s = s.replace('sqrt', '√')
        return s

    def crear_placeholder(icon_name, title, subtitle, color):
        return ft.Container(
            content=ft.Column([
                ft.Icon(icon_name, size=44, color=color),
                ft.Text(title, size=15, weight=ft.FontWeight.BOLD, color="#475569"),
                ft.Text(subtitle, size=12, color="#94A3B8", text_align=ft.TextAlign.CENTER),
            ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6),
            alignment=ft.Alignment(0, 0),
            expand=True,
            padding=20
        )

    def build_steps_list(steps, color, step_pad=12):
        controls = []
        for i, step_data in enumerate(steps):
            title = step_data[0]
            detail = step_data[1]
            img_b64 = step_data[2] if len(step_data) > 2 else None
            
            content_col = [
                ft.Text(title, size=13, weight=ft.FontWeight.BOLD, color="#1E293B"),
            ]
            if detail:
                content_col.append(ft.Text(detail, size=13, color="#475569", font_family="monospace" if ("=" in detail or "\n" in detail) else None))
            if img_b64:
                content_col.append(
                    ft.Container(
                        content=ft.Image(src=f"data:image/png;base64,{img_b64}", fit="contain"),
                        alignment=ft.Alignment(0, 0),
                    )
                )
                
            step_row = ft.Row([
                ft.Container(
                    content=ft.Text(str(i+1), size=11, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                    bgcolor=color,
                    width=22,
                    height=22,
                    border_radius=11,
                    alignment=ft.Alignment(0, 0)
                ),
                ft.Column(content_col, spacing=2, expand=True)
            ], vertical_alignment=ft.CrossAxisAlignment.START)
            
            controls.append(
                ft.Container(
                    content=step_row,
                    padding=step_pad,
                    bgcolor="#F8FAFC",
                    border_radius=8,
                    border=ft.Border.all(1, "#E2E8F0")
                )
            )
            
            if i < len(steps) - 1:
                controls.append(
                    ft.Row([
                        ft.Container(width=10),
                        ft.Container(width=2, height=10, bgcolor="#E2E8F0")
                    ])
                )
                
        return ft.Column(controls, spacing=0)

    # ==========================================
    # VISTA 1: TRIGONOMETRÍA
    # ==========================================
    trig_angulo = ft.TextField(label="Ángulo (°)", expand=1, focused_border_color=ft.Colors.BLUE_500, **input_style)
    trig_co = ft.TextField(label="Cat. Opuesto", expand=1, focused_border_color=ft.Colors.BLUE_500, **input_style)
    trig_ca = ft.TextField(label="Cat. Adyacente", expand=1, focused_border_color=ft.Colors.BLUE_500, **input_style)
    trig_h = ft.TextField(label="Hipotenusa", expand=1, focused_border_color=ft.Colors.BLUE_500, **input_style)
    trig_error = ft.Text(color=ft.Colors.RED_600, weight=ft.FontWeight.W_500, size=13)
    
    trig_canvas_container = ft.Container(visible=False, padding=0, height=250, alignment=ft.Alignment(0, 0))
    
    trig_res_angulo = ft.Text(size=15, color="#334155")
    trig_res_co = ft.Text(size=15, color="#334155")
    trig_res_ca = ft.Text(size=15, color="#334155")
    trig_res_h = ft.Text(size=15, color="#334155")
    
    trig_res_sen = ft.Text(size=15, color=ft.Colors.BLUE_700, weight=ft.FontWeight.W_500)
    trig_res_cos = ft.Text(size=15, color=ft.Colors.BLUE_700, weight=ft.FontWeight.W_500)
    trig_res_tan = ft.Text(size=15, color=ft.Colors.BLUE_700, weight=ft.FontWeight.W_500)
    trig_res_csc = ft.Text(size=15, color=ft.Colors.BLUE_700, weight=ft.FontWeight.W_500)
    trig_res_sec = ft.Text(size=15, color=ft.Colors.BLUE_700, weight=ft.FontWeight.W_500)
    trig_res_cot = ft.Text(size=15, color=ft.Colors.BLUE_700, weight=ft.FontWeight.W_500)

    trig_placeholder = panel(
        crear_placeholder(ft.Icons.GRID_VIEW_ROUNDED, "Esperando Datos", "Ingresa al menos 2 valores conocidos en el panel de la izquierda y haz clic en calcular.", ft.Colors.BLUE_400),
        height=340
    )

    def toggle_procedimiento_trig(e):
        if not trig_steps_data: return
        def close_dlg_instance(ev):
            dlg.open = False
            ev.control.page.update()
        dlg = ft.AlertDialog(
            modal=True,
            title=ft.Row([
                ft.Icon(ft.Icons.RECEIPT_LONG, color="#2563EB"),
                ft.Text("Procedimiento Paso a Paso", weight=ft.FontWeight.W_700, size=16, color="#0F172A", expand=True),
            ], spacing=8),
            content=ft.Container(
                width=dialog_width(550), padding=0,
                content=ft.Column([build_steps_list(trig_steps_data, ft.Colors.BLUE_600)], tight=True, scroll=ft.ScrollMode.AUTO)
            ),
            actions=[ft.TextButton("Cerrar", on_click=close_dlg_instance)],
            actions_alignment=ft.MainAxisAlignment.END,
            shape=ft.RoundedRectangleBorder(radius=16)
        )
        if dlg not in page.overlay: page.overlay.append(dlg)
        dlg.open = True
        page.update()

    btn_ver_procedimiento_trig = ft.Button(
        "Ver Procedimiento Paso a Paso", icon=ft.Icons.RECEIPT_LONG,
        on_click=toggle_procedimiento_trig, disabled=True,
        expand=True, height=42, bgcolor="#FFFFFF", color="#2563EB",
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8), side=ft.BorderSide(1, "#93C5FD"))
    )

    trig_results_column = ft.Column([
        panel(
            ft.Column([
                ft.Container(content=trig_canvas_container, alignment=ft.Alignment(0,0)),
                ft.Divider(color="#F1F5F9", height=20),
                ft.Row([btn_ver_procedimiento_trig], alignment=ft.MainAxisAlignment.CENTER)
            ])
        )
    ], spacing=20, visible=False)

    def calcular_trig(e):
        trig_error.value = ""
        def parse(tf, nombre):
            val = tf.value.strip()
            if not val: return None
            try:
                v = float(val)
                return v
            except ValueError:
                raise ValueError(f"Por favor ingresa un número válido en el campo '{nombre}'.")
            
        try:
            ang = parse(trig_angulo, "Ángulo (°)")
            co = parse(trig_co, "Cat. Opuesto")
            ca = parse(trig_ca, "Cat. Adyacente")
            h = parse(trig_h, "Hipotenusa")
            (r_ang, r_co, r_ca, r_h), razones = calcular_triangulo(ang, co, h, ca)
            trig_res_angulo.value = f"📐 Ángulo: {format_val(r_ang)}°"
            trig_res_co.value = f"📏 Cat. Opuesto: {format_val(r_co)}"
            trig_res_ca.value = f"📏 Cat. Adyacente: {format_val(r_ca)}"
            trig_res_h.value = f"📏 Hipotenusa: {format_val(r_h)}"
            
            trig_res_sen.value = f"Seno: {format_val(razones['sen'])}"
            trig_res_cos.value = f"Coseno: {format_val(razones['cos'])}"
            trig_res_tan.value = f"Tangente: {format_val(razones['tan'])}"
            trig_res_csc.value = f"Cosecante: {format_val(razones['csc'])}"
            trig_res_sec.value = f"Secante: {format_val(razones['sec'])}"
            trig_res_cot.value = f"Cotangente: {format_val(razones['cot'])}"
            
            # Generar imagen LaTeX de lados
            fig_lados = generar_imagen_lados(ang, co, ca, h, r_ang, r_co, r_ca, r_h)
            buf_lados = io.BytesIO()
            fig_lados.savefig(buf_lados, format="png", bbox_inches='tight', transparent=True, dpi=120)
            buf_lados.seek(0)
            img_lados_base64 = base64.b64encode(buf_lados.read()).decode("utf-8")
            plt.close(fig_lados)

            # Generar imagen LaTeX de razones
            fig_razones = generar_imagen_razones(r_ang, r_co, r_ca, r_h, razones)
            buf_razones = io.BytesIO()
            fig_razones.savefig(buf_razones, format="png", bbox_inches='tight', transparent=True, dpi=120)
            buf_razones.seek(0)
            img_razones_base64 = base64.b64encode(buf_razones.read()).decode("utf-8")
            plt.close(fig_razones)
            
            trig_steps_data.clear()
            
            trig_steps_data.extend([
                ("Datos Iniciales Conocidos", f"Ángulo = {ang if ang else r_ang}°, Cateto Adyacente = {ca if ca else r_ca}, ..."),
                ("Cálculo de Lados y Ángulo Faltantes", None, img_lados_base64),
                ("Cálculo de Razones Trigonométricas", None, img_razones_base64)
            ])
            
            btn_ver_procedimiento_trig.disabled = False
            
            fig_trig = generar_figura_trigonometria(r_co, r_ca, r_h, r_ang)
            buf = io.BytesIO()
            fig_trig.savefig(buf, format="png", bbox_inches='tight', transparent=True)
            buf.seek(0)
            img_base64 = base64.b64encode(buf.read()).decode("utf-8")
            plt.close(fig_trig)
            
            trig_canvas_container.content = ft.Image(src=f"data:image/png;base64,{img_base64}", fit="contain")
            trig_canvas_container.visible = True
            
            trig_placeholder.visible = False
            trig_results_column.visible = True
            
        except Exception as ex:
            trig_error.value = str(ex)
            trig_canvas_container.visible = False
            trig_placeholder.visible = True
            trig_results_column.visible = False
            
        page.update()

    def limpiar_trig(e):
        for tf in [trig_angulo, trig_co, trig_ca, trig_h]: tf.value = ""
        trig_error.value = ""
        for t in [trig_res_angulo, trig_res_co, trig_res_ca, trig_res_h, trig_res_sen, trig_res_cos, trig_res_tan, trig_res_csc, trig_res_sec, trig_res_cot]:
            t.value = ""
        trig_canvas_container.visible = False
        trig_placeholder.visible = True
        trig_results_column.visible = False
        btn_ver_procedimiento_trig.disabled = True
        page.update()

    view_trigonometria = ft.Container(
        content=ft.Column([
            page_header("Simulador Trigonométrico", "Ingresa al menos 2 valores conocidos para calcular el resto.", ft.Icons.CHANGE_HISTORY, ft.Colors.BLUE_600),
            
            ft.ResponsiveRow([
                panel(
                    ft.Column([
                        section_title("DATOS CONOCIDOS", ft.Colors.BLUE_600),
                        ft.ResponsiveRow([
                            ft.Container(trig_angulo, col={"xs": 12, "sm": 6}),
                            ft.Container(trig_h, col={"xs": 12, "sm": 6}),
                        ], spacing=12, run_spacing=12),
                        ft.ResponsiveRow([
                            ft.Container(trig_co, col={"xs": 12, "sm": 6}),
                            ft.Container(trig_ca, col={"xs": 12, "sm": 6}),
                        ], spacing=12, run_spacing=12),
                        ft.Container(height=10),
                        ft.ResponsiveRow([
                            ft.Container(
                                ft.Row([ft.Button("Calcular", icon=ft.Icons.CALCULATE, on_click=calcular_trig, bgcolor=ft.Colors.BLUE_600, color=ft.Colors.WHITE, height=45, expand=1)]),
                                col={"xs": 12, "sm": 6},
                            ),
                            ft.Container(
                                ft.Row([ft.OutlinedButton("Limpiar", icon=ft.Icons.CLEANING_SERVICES, on_click=limpiar_trig, height=45, expand=1)]),
                                col={"xs": 12, "sm": 6},
                            ),
                        ], spacing=10, run_spacing=10),
                        trig_error,
                    ]),
                    col={"xs": 12, "sm": 12, "md": 5, "lg": 5}
                ),
                
                ft.Column([
                    trig_placeholder,
                    trig_results_column
                ], col={"xs": 12, "sm": 12, "md": 7, "lg": 7})
                
            ], vertical_alignment=ft.CrossAxisAlignment.START, spacing=24, run_spacing=24)
            
        ], scroll=ft.ScrollMode.HIDDEN),
        padding=40, expand=True, alignment=ft.Alignment(-1, -1)
    )

    # ==========================================
    # VISTA 2: FIGURAS GEOMÉTRICAS
    # ==========================================
    fig_inputs = ft.Column(spacing=15)
    fig_error = ft.Text(color=ft.Colors.RED_600, weight=ft.FontWeight.W_500, size=13)
    fig_res_area = ft.Text(size=22, weight=ft.FontWeight.W_700, color=ft.Colors.GREEN_700)
    fig_res_perim = ft.Text(size=22, weight=ft.FontWeight.W_700, color=ft.Colors.GREEN_700)
    fig_canvas_container = ft.Container(visible=False, padding=0, alignment=ft.Alignment(0, 0))

    tf_refs = {}

    def change_figura(e=None):
        fig_inputs.controls.clear()
        tf_refs.clear()
        fig_error.value = ""
        fig_res_area.value = ""
        fig_res_perim.value = ""
        fig_canvas_container.visible = False
        
        fig_placeholder.visible = True
        fig_results_container.visible = False
        
        sel = figura_dropdown.value
        w_full = 390
        w_half = 185
        w_third = 116
        
        if sel == "Cuadrado":
            tf_refs['lado'] = ft.TextField(label="Lado", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            fig_inputs.controls.append(ft.Row([tf_refs['lado']]))
        elif sel == "Rectángulo":
            tf_refs['base'] = ft.TextField(label="Base", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            tf_refs['altura'] = ft.TextField(label="Altura", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            fig_inputs.controls.append(ft.ResponsiveRow([
                ft.Container(tf_refs['base'], col={"xs": 12, "sm": 6}),
                ft.Container(tf_refs['altura'], col={"xs": 12, "sm": 6}),
            ], spacing=12, run_spacing=12))
        elif sel == "Círculo":
            tf_refs['radio'] = ft.TextField(label="Radio", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            fig_inputs.controls.append(ft.Row([tf_refs['radio']]))
        elif sel == "Triángulo":
            tf_refs['base'] = ft.TextField(label="Base", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            tf_refs['altura'] = ft.TextField(label="Altura", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            tf_refs['l1'] = ft.TextField(label="Lado 1", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            tf_refs['l2'] = ft.TextField(label="Lado 2", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            tf_refs['l3'] = ft.TextField(label="Lado 3", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            fig_inputs.controls.extend([
                ft.ResponsiveRow([
                    ft.Container(tf_refs['base'], col={"xs": 12, "sm": 6}),
                    ft.Container(tf_refs['altura'], col={"xs": 12, "sm": 6}),
                ], spacing=12, run_spacing=12),
                ft.Divider(height=10, color="transparent"),
                ft.Text("Lados (Opcional para Perímetro):", color="#64748B", size=12),
                ft.ResponsiveRow([
                    ft.Container(tf_refs['l1'], col={"xs": 12, "sm": 4}),
                    ft.Container(tf_refs['l2'], col={"xs": 12, "sm": 4}),
                    ft.Container(tf_refs['l3'], col={"xs": 12, "sm": 4}),
                ], spacing=12, run_spacing=12)
            ])
        elif sel == "Polígono Regular":
            tf_refs['n_lados'] = ft.TextField(label="Nº Lados", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            tf_refs['lado'] = ft.TextField(label="Long. Lado", expand=1, focused_border_color=ft.Colors.GREEN_500, **input_style)
            fig_inputs.controls.append(ft.ResponsiveRow([
                ft.Container(tf_refs['n_lados'], col={"xs": 12, "sm": 6}),
                ft.Container(tf_refs['lado'], col={"xs": 12, "sm": 6}),
            ], spacing=12, run_spacing=12))
            
        page.update()

    figura_dropdown = ft.Dropdown(
        label="Selecciona una figura",
        options=[
            ft.dropdown.Option("Cuadrado"),
            ft.dropdown.Option("Rectángulo"),
            ft.dropdown.Option("Círculo"),
            ft.dropdown.Option("Triángulo"),
            ft.dropdown.Option("Polígono Regular"),
        ],
        expand=True, border_color="#CBD5E1", border_radius=8,
        bgcolor="#FFFFFF", color="#1E293B", focused_border_color=ft.Colors.GREEN_500,
        on_select=change_figura
    )

    fig_placeholder = panel(
        crear_placeholder(ft.Icons.SHAPE_LINE_ROUNDED, "Esperando Datos", "Selecciona una figura e ingresa sus dimensiones a la izquierda para comenzar.", ft.Colors.GREEN_400),
    )

    def toggle_procedimiento_geo(e):
        if not geo_steps_data: return
        def close_dlg_instance(ev):
            dlg.open = False
            ev.control.page.update()
        dlg = ft.AlertDialog(
            modal=True,
            title=ft.Row([
                ft.Icon(ft.Icons.RECEIPT_LONG, color="#16A34A"),
                ft.Text("Procedimiento Paso a Paso", weight=ft.FontWeight.W_700, size=16, color="#0F172A", expand=True),
            ], spacing=8),
            content=ft.Container(
                width=dialog_width(550), padding=0,
                content=ft.Column([build_steps_list(geo_steps_data, ft.Colors.GREEN_600)], tight=True, scroll=ft.ScrollMode.AUTO)
            ),
            actions=[ft.TextButton("Cerrar", on_click=close_dlg_instance)],
            actions_alignment=ft.MainAxisAlignment.END,
            shape=ft.RoundedRectangleBorder(radius=16)
        )
        if dlg not in page.overlay: page.overlay.append(dlg)
        dlg.open = True
        page.update()

    btn_ver_procedimiento_geo = ft.Button(
        "Ver Procedimiento Paso a Paso", icon=ft.Icons.RECEIPT_LONG,
        on_click=toggle_procedimiento_geo, disabled=True,
        expand=True, height=42, bgcolor="#FFFFFF", color="#16A34A",
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8), side=ft.BorderSide(1, "#86EFAC"))
    )

    fig_results_container = panel(
        ft.Column([
            ft.ResponsiveRow([
                ft.Column([
                    ft.Column([
                        ft.Text("ÁREA", size=12, color="#64748B", weight=ft.FontWeight.BOLD),
                        fig_res_area
                    ]),
                    ft.Container(height=10),
                    ft.Column([
                        ft.Text("PERÍMETRO", size=12, color="#64748B", weight=ft.FontWeight.BOLD),
                        fig_res_perim
                    ])
                ], col={"xs": 12, "sm": 5}, alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(content=fig_canvas_container, height=250, alignment=ft.Alignment(0,0), col={"xs": 12, "sm": 7})
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER, spacing=16, run_spacing=16),
            ft.Divider(color="#F1F5F9", height=15),
            ft.Row([btn_ver_procedimiento_geo], alignment=ft.MainAxisAlignment.CENTER)
        ]),
        visible=False
    )

    def calcular_figura(e: Any):
        fig_error.value = ""
        sel = figura_dropdown.value
        if not sel:
            fig_error.value = "Primero selecciona una figura geométrica."
            fig_placeholder.visible = True
            fig_results_container.visible = False
            page.update()
            return
            
        def get_val(key):
            try: 
                v = float(tf_refs[key].value)
                if v <= 0: raise ValueError
                return v
            except:
                if key in ['l1','l2','l3']: return 0
                raise ValueError(f"Ingresa un número válido (> 0) para '{tf_refs[key].label}'")

        try:
            param_vals = {}
            if sel == "Cuadrado":
                l = get_val('lado')
                param_vals['lado'] = l
                a, p = cp.calcular_cuadrado(l)
            elif sel == "Rectángulo":
                b, h = get_val('base'), get_val('altura')
                param_vals['base'] = b
                param_vals['altura'] = h
                a, p = cp.calcular_rectangulo(b, h)
            elif sel == "Círculo":
                r = get_val('radio')
                param_vals['radio'] = r
                a, p = cp.calcular_circulo(r)
            elif sel == "Triángulo":
                b, h, l1, l2, l3 = get_val('base'), get_val('altura'), get_val('l1'), get_val('l2'), get_val('l3')
                param_vals['base'] = b
                param_vals['altura'] = h
                a, p = cp.calcular_triangulo(b, h, l1, l2, l3)
            elif sel == "Polígono Regular":
                n, l = int(get_val('n_lados')), get_val('lado')
                if n < 3: raise ValueError("Un polígono debe tener al menos 3 lados.")
                param_vals['n_lados'] = n
                param_vals['lado'] = l
                a, p = cp.calcular_poligono_regular(n, l)
                
            fig_res_area.value = f"Área: {format_val(a)}"
            fig_res_perim.value = f"Perímetro: {format_val(p)}"
            
            # Procedimiento Paso a Paso (LaTeX Image)
            fig_proc = generar_procedimiento_geometria_imagen(sel, param_vals, a, p)
            buf_proc = io.BytesIO()
            fig_proc.savefig(buf_proc, format="png", bbox_inches='tight', transparent=True, dpi=120)
            buf_proc.seek(0)
            img_proc_base64 = base64.b64encode(buf_proc.read()).decode("utf-8")
            plt.close(fig_proc)
            
            geo_steps_data.clear()
            geo_steps_data.extend([("Fórmulas y Sustitución", None, img_proc_base64)])
            btn_ver_procedimiento_geo.disabled = False
            
            fig_geo = generar_figura_geometria(sel, param_vals)
            buf = io.BytesIO()
            fig_geo.savefig(buf, format="png", bbox_inches='tight', transparent=True)
            buf.seek(0)
            img_base64 = base64.b64encode(buf.read()).decode("utf-8")
            plt.close(fig_geo)
            
            fig_canvas_container.content = ft.Image(src=f"data:image/png;base64,{img_base64}", fit="contain")
            fig_canvas_container.visible = True
            
            fig_placeholder.visible = False
            fig_results_container.visible = True
            
        except ValueError as ex:
            fig_error.value = str(ex)
            fig_canvas_container.visible = False
            fig_placeholder.visible = True
            fig_results_container.visible = False
        except Exception as ex:
            fig_error.value = f"Error inesperado: {str(ex)}"
            fig_canvas_container.visible = False
            fig_placeholder.visible = True
            fig_results_container.visible = False
            
        page.update()

    view_figuras = ft.Container(
        content=ft.Column([
            page_header("Geometría Clásica", "Calcula el área y perímetro de formas geométricas.", ft.Icons.SHAPE_LINE, ft.Colors.GREEN_600),
            
            ft.ResponsiveRow([
                panel(
                    ft.Column([
                        section_title("SELECCIÓN Y DATOS", ft.Colors.GREEN_700),
                        ft.Row([figura_dropdown]),
                        ft.Container(content=fig_inputs, padding=ft.Padding.only(top=10, bottom=15)),
                        ft.Row([
                            ft.Button("Calcular Figura", icon=ft.Icons.CALCULATE, on_click=calcular_figura, bgcolor=ft.Colors.GREEN_600, color=ft.Colors.WHITE, height=45, expand=1)
                        ]),
                        fig_error,
                    ]),
                    col={"xs": 12, "sm": 12, "md": 5, "lg": 5}
                ),
                
                ft.Column([
                    fig_placeholder,
                    fig_results_container
                ], col={"xs": 12, "sm": 12, "md": 7, "lg": 7})
            ], vertical_alignment=ft.CrossAxisAlignment.START, spacing=24, run_spacing=24)
        ], scroll=ft.ScrollMode.HIDDEN),
        padding=40, expand=True, visible=False, alignment=ft.Alignment(-1, -1)
    )
    # VISTA 3: PENDIENTE (DERIVADA)
    # ==========================================
    w_pend = 185
    pend_x1 = ft.TextField(label="X₁", expand=1, focused_border_color=ft.Colors.PURPLE_500, **input_style)
    pend_y1 = ft.TextField(label="Y₁", expand=1, focused_border_color=ft.Colors.PURPLE_500, **input_style)
    pend_x2 = ft.TextField(label="X₂", expand=1, focused_border_color=ft.Colors.PURPLE_500, **input_style)
    pend_y2 = ft.TextField(label="Y₂", expand=1, focused_border_color=ft.Colors.PURPLE_500, **input_style)
    
    pend_error = ft.Text(color=ft.Colors.RED_600, weight=ft.FontWeight.W_500, size=13)
    pend_placeholder_container = ft.Container(
        content=crear_placeholder(ft.Icons.SHOW_CHART, "Sin Resultados", "Ingresa las coordenadas de los puntos a la izquierda.", ft.Colors.PURPLE_400),
        expand=True,
        alignment=ft.Alignment(0, 0)
    )

    pend_res_m = ft.Text(size=36, weight=ft.FontWeight.W_800, color="#0F172A", selectable=True)
    
    def toggle_procedimiento_pend(e):
        if not pend_steps_data: return
        def close_dlg_instance(ev):
            dlg.open = False
            ev.control.page.update()
        dlg = ft.AlertDialog(
            modal=True,
            title=ft.Row([
                ft.Icon(ft.Icons.RECEIPT_LONG, color="#9333EA"),
                ft.Text("Procedimiento Paso a Paso", weight=ft.FontWeight.W_700, size=16, color="#0F172A", expand=True),
            ], spacing=8),
            content=ft.Container(
                width=dialog_width(550), padding=0,
                content=ft.Column([build_steps_list(pend_steps_data, ft.Colors.PURPLE_600)], tight=True, scroll=ft.ScrollMode.AUTO)
            ),
            actions=[ft.TextButton("Cerrar", on_click=close_dlg_instance)],
            actions_alignment=ft.MainAxisAlignment.END,
            shape=ft.RoundedRectangleBorder(radius=16)
        )
        if dlg not in page.overlay: page.overlay.append(dlg)
        dlg.open = True
        page.update()

    btn_ver_procedimiento_pend = ft.Button(
        "Ver Procedimiento Paso a Paso", icon=ft.Icons.RECEIPT_LONG,
        on_click=toggle_procedimiento_pend, disabled=True,
        expand=True, height=42, bgcolor="#FFFFFF", color="#9333EA",
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8), side=ft.BorderSide(1, "#D8B4FE"))
    )

    pend_results_column = ft.Column([
        ft.Row([
            ft.Icon(ft.Icons.FACT_CHECK_OUTLINED, color="#9333EA", size=20),
            ft.Text("RESULTADO EXACTO", weight=ft.FontWeight.W_700, color="#64748B", size=12)
        ]),
        ft.Divider(color="#F1F5F9", height=8),
        pend_res_m,
        ft.Divider(color="#F1F5F9", height=8),
        ft.Row([btn_ver_procedimiento_pend])
    ], alignment=ft.MainAxisAlignment.START, spacing=6, tight=True, visible=False)

    pend_right_card = panel(
        ft.Column([pend_placeholder_container, pend_results_column], expand=True),
    )
    
    pend_chart_container = ft.Container(
        height=450, visible=False, alignment=ft.Alignment(0, 0)
    )
    responsive_charts.append(pend_chart_container)

    def abrir_interactivo_pend(e):
        data = pend_chart_container.data
        if data:
            fig = generar_figura_pendiente(data["x1"], data["y1"], data["x2"], data["y2"], data["m"])
            plt.show()

    btn_interactivo_pend = ft.Button(
        "Abrir Gráfico Interactivo", icon=ft.Icons.OPEN_IN_NEW,
        on_click=abrir_interactivo_pend, visible=False,
        bgcolor=ft.Colors.PURPLE_800, color=ft.Colors.WHITE
    )

    def calcular_pend(e):
        pend_error.value = ""
        btn_ver_procedimiento_pend.disabled = True
        def parse(tf):
            val = tf.value.strip()
            if not val: raise ValueError(f"Falta el valor para {tf.label}")
            try: return float(val)
            except: raise ValueError(f"Entrada inválida en {tf.label}")
            
        try:
            x1, y1, x2, y2 = parse(pend_x1), parse(pend_y1), parse(pend_x2), parse(pend_y2)
            m, proc = calcular_pendiente(x1, y1, x2, y2)
            
            # Procedimiento Paso a Paso (LaTeX Image)
            fig_proc = generar_procedimiento_pendiente_imagen(x1, y1, x2, y2, m)
            buf_proc = io.BytesIO()
            fig_proc.savefig(buf_proc, format="png", bbox_inches='tight', transparent=True, dpi=120)
            buf_proc.seek(0)
            img_proc_base64 = base64.b64encode(buf_proc.read()).decode("utf-8")
            plt.close(fig_proc)
            
            pend_steps_data.clear()
            pend_steps_data.extend([
                ("Datos del Problema", f"P1({x1}, {y1}), P2({x2}, {y2})"),
                ("Cálculo de la Pendiente", None, img_proc_base64)
            ])
            
            pend_res_m.value = f"m = {format_val(m)}"
            
            btn_ver_procedimiento_pend.disabled = False
            pend_placeholder_container.visible = False
            pend_results_column.visible = True
            
            fig = generar_figura_pendiente(x1, y1, x2, y2, m)
            buf = io.BytesIO()
            fig.savefig(buf, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf.seek(0)
            img_base64 = base64.b64encode(buf.read()).decode("utf-8")
            plt.close(fig)
            
            pend_chart_container.content = ft.InteractiveViewer(
                content=ft.Image(src=f"data:image/png;base64,{img_base64}", fit="contain"),
                max_scale=5.0,
                min_scale=0.5,
                boundary_margin=ft.Margin.all(50)
            )
            pend_chart_container.data = {"x1": x1, "y1": y1, "x2": x2, "y2": y2, "m": m}
            pend_chart_container.visible = True
            btn_interactivo_pend.visible = True
            
        except ValueError as ex:
            pend_error.value = str(ex)
            pend_placeholder_container.visible = True
            pend_results_column.visible = False
            pend_chart_container.visible = False
            btn_interactivo_pend.visible = False
        except Exception as ex:
            pend_error.value = f"Error: {str(ex)}"
            pend_placeholder_container.visible = True
            pend_results_column.visible = False
            pend_chart_container.visible = False
            btn_interactivo_pend.visible = False
            
        page.update()

    view_pendiente = ft.Container(
        content=ft.Column([
            page_header("Cálculo de Pendiente", "Calcula la pendiente (m) de una recta dados dos puntos y visualiza el procedimiento paso a paso.", ft.Icons.SHOW_CHART, ft.Colors.PURPLE_600),
            
            ft.ResponsiveRow([
                panel(
                    ft.Column([
                        section_title("COORDENADAS", ft.Colors.PURPLE_700),
                        ft.Text("Punto A", weight=ft.FontWeight.BOLD, color=ft.Colors.RED_600, size=13),
                        ft.ResponsiveRow([
                            ft.Container(pend_x1, col={"xs": 6, "sm": 6}),
                            ft.Container(pend_y1, col={"xs": 6, "sm": 6}),
                        ], spacing=12, run_spacing=12),
                        ft.Container(height=5),
                        ft.Text("Punto B", weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_600, size=13),
                        ft.ResponsiveRow([
                            ft.Container(pend_x2, col={"xs": 6, "sm": 6}),
                            ft.Container(pend_y2, col={"xs": 6, "sm": 6}),
                        ], spacing=12, run_spacing=12),
                        ft.Container(height=10),
                        ft.Row([
                            ft.Button("Calcular Recta", icon=ft.Icons.SHOW_CHART, on_click=calcular_pend, bgcolor=ft.Colors.PURPLE_600, color=ft.Colors.WHITE, height=45, expand=1)
                        ]),
                        pend_error,
                    ]),
                    col={"xs": 12, "sm": 12, "md": 5, "lg": 5}
                ),
                # Columna Derecha: Resultados
                ft.Container(
                    content=pend_right_card,
                    col={"xs": 12, "sm": 12, "md": 7, "lg": 7}
                )
            ], vertical_alignment=ft.CrossAxisAlignment.START, spacing=24, run_spacing=24),
            
            ft.Container(height=15),
            
            panel(
                ft.Column([
                    pend_chart_container,
                    ft.Row([btn_interactivo_pend], alignment=ft.MainAxisAlignment.END)
                ]),
            )
        ], scroll=ft.ScrollMode.HIDDEN),
        padding=40, expand=True, visible=False, alignment=ft.Alignment(-1, -1)
    )

    # ==========================================
    # VISTA 4: INTEGRAL DEFINIDA (REFINAMIENTO UI/UX)
    # ==========================================
    
    estado_teclado = {"activo": None}

    def set_foco(e):
        estado_teclado["activo"] = e.control
    
    # Inputs con Auto-Focus tracker
    int_func = ft.TextField(label="Función f(x)", expand=1, focused_border_color=ft.Colors.INDIGO_500, on_focus=set_foco, **input_style, hint_text="Ej: x**2 + 2*x", prefix_icon=ft.Icons.FUNCTIONS)
    int_a = ft.TextField(label="Límite a (inf)", expand=1, focused_border_color=ft.Colors.INDIGO_500, on_focus=set_foco, **input_style, prefix_icon=ft.Icons.ARROW_DOWNWARD)
    int_b = ft.TextField(label="Límite b (sup)", expand=1, focused_border_color=ft.Colors.INDIGO_500, on_focus=set_foco, **input_style, prefix_icon=ft.Icons.ARROW_UPWARD)
    
    int_error = ft.Text(color=ft.Colors.RED_600, weight=ft.FontWeight.W_500, size=13)
    
    # Textos de Resultados Duales
    int_res_area_frac = ft.Text(size=36, weight=ft.FontWeight.W_800, color="#0F172A", selectable=True)
    int_res_area_dec = ft.Text(size=18, color="#64748B", weight=ft.FontWeight.W_500, selectable=True)
    int_res_err = ft.Text(size=13, color="#94A3B8", italic=True)
    
    # Contenedores
    int_chart_container = ft.Container(
        height=450, visible=False, alignment=ft.Alignment(0, 0)
    )
    responsive_charts.append(int_chart_container)

    def abrir_interactivo_int(e):
        data = int_chart_container.data
        if data:
            fig = generar_figura_integral(data["func_str"], data["a_val"], data["b_val"], data["area_num"])
            plt.show()

    btn_interactivo_int = ft.Button(
        "Abrir Gráfico Interactivo", icon=ft.Icons.OPEN_IN_NEW,
        on_click=abrir_interactivo_int, visible=False,
        bgcolor="#1E293B", color=ft.Colors.WHITE
    )

    int_procedimiento_container = ft.Container(visible=False, padding=10, alignment=ft.Alignment(-1, -1), bgcolor="#FFFFFF", border_radius=16, border=ft.Border.all(1, "#E2E8F0"))

    # --- TECLADO VIRTUAL ---

    def set_cursor(e):
        try:
            page.mouse_cursor = ft.MouseCursor.CLICK if e.data == "true" else None
            page.update()
        except:
            pass
    def btn_teclado(text, append_val, color_bg="#F8FAFC", font_w=ft.FontWeight.NORMAL, expand=1):
        def on_click(e):
            tf = estado_teclado["activo"]
            if not tf: tf = int_func
            if text == "DEL": tf.value = (tf.value or "")[:-1]
            elif text == "C": tf.value = ""
            else: tf.value = (tf.value or "") + append_val
            page.update()
            
        return ft.Button(
            text, 
            on_click=on_click, 
            bgcolor=color_bg, color="#0F172A", 
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6), padding=0),
            expand=expand, height=42, on_hover=set_cursor
        )

    teclado_virtual = ft.Container(
        content=ft.Column([
            ft.Row([btn_teclado("x", "x", "#E2E8F0", ft.FontWeight.BOLD), btn_teclado("sin", "sin("), btn_teclado("cos", "cos("), btn_teclado("tan", "tan("), btn_teclado("π", "pi", "#E2E8F0"), btn_teclado("C", "C", "#FECDD3")], spacing=5),
            ft.Row([btn_teclado("7", "7"), btn_teclado("8", "8"), btn_teclado("9", "9"), btn_teclado("(", "("), btn_teclado(")", ")"), btn_teclado("DEL", "DEL", "#FECACA")], spacing=5),
            ft.Row([btn_teclado("4", "4"), btn_teclado("5", "5"), btn_teclado("6", "6"), btn_teclado("*", "*", "#E0E7FF"), btn_teclado("/", "/", "#E0E7FF"), btn_teclado("^", "**", "#E0E7FF")], spacing=5),
            ft.Row([btn_teclado("1", "1"), btn_teclado("2", "2"), btn_teclado("3", "3"), btn_teclado("+", "+", "#E0E7FF"), btn_teclado("-", "-", "#E0E7FF"), btn_teclado("e", "E", "#E2E8F0")], spacing=5),
            ft.Row([btn_teclado("0", "0", expand=2), btn_teclado(".", "."), btn_teclado(",", ","), btn_teclado("ln", "log("), btn_teclado("√", "sqrt(")], spacing=5),
        ], spacing=6),
        padding=10, bgcolor="#FFFFFF", border_radius=12, border=ft.Border.all(1, "#E2E8F0"),
        visible=False
    )
    
    def toggle_teclado(e):
        teclado_virtual.visible = not teclado_virtual.visible
        btn_toggle_teclado.icon = ft.Icons.KEYBOARD_ARROW_UP if teclado_virtual.visible else ft.Icons.KEYBOARD
        page.update()
        
    btn_toggle_teclado = ft.TextButton("Teclado Matemático Inteligente", icon=ft.Icons.KEYBOARD, on_click=toggle_teclado, style=ft.ButtonStyle(color="#2563EB"))

    def toggle_procedimiento(e):
        if not integral_steps_data: return
        
        def close_dlg_instance(ev):
            dlg.open = False
            ev.control.page.update()

        dlg = ft.AlertDialog(
            modal=True,
            title=ft.Row([
                ft.Icon(ft.Icons.RECEIPT_LONG, color="#6366F1"),
                ft.Text("Procedimiento Paso a Paso", weight=ft.FontWeight.W_700, size=16, color="#0F172A", expand=True),
            ], spacing=8),
            content=ft.Container(
                width=dialog_width(550), padding=0,
                content=ft.Column([build_steps_list(integral_steps_data, ft.Colors.INDIGO_600)], tight=True, scroll=ft.ScrollMode.AUTO)
            ),
            actions=[
                ft.TextButton("Cerrar", on_click=close_dlg_instance)
            ],
            actions_alignment=ft.MainAxisAlignment.END,
            shape=ft.RoundedRectangleBorder(radius=16)
        )
        if dlg not in page.overlay: page.overlay.append(dlg)
        dlg.open = True
        page.update()

    btn_ver_procedimiento = ft.Button(
        "Ver Procedimiento Paso a Paso", icon=ft.Icons.RECEIPT_LONG,
        on_click=toggle_procedimiento, disabled=True,
        expand=True, height=42, bgcolor="#FFFFFF", color="#2563EB",
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),
            side=ft.BorderSide(1, "#BFDBFE")
        ),
        on_hover=set_cursor
    )

    int_placeholder_container = ft.Container(
        content=crear_placeholder(ft.Icons.FACT_CHECK_OUTLINED, "Sin Resultados", "Define la función y límites a la izquierda para obtener los resultados.", ft.Colors.INDIGO_400),
        expand=True,
        alignment=ft.Alignment(0, 0)
    )
    
    int_results_column = ft.Column([
        ft.Row([
            ft.Icon(ft.Icons.FACT_CHECK_OUTLINED, color="#2563EB", size=20),
            ft.Text("RESULTADO EXACTO", weight=ft.FontWeight.W_700, color="#64748B", size=12)
        ]),
        ft.Divider(color="#F1F5F9", height=8),
        int_res_area_frac,
        int_res_area_dec,
        int_res_err,
        ft.Divider(color="#F1F5F9", height=8),
        ft.Row([btn_ver_procedimiento])
    ], alignment=ft.MainAxisAlignment.START, spacing=6, tight=True, visible=False)

    int_right_card = panel(
        ft.Column([
            int_placeholder_container,
            int_results_column
        ], expand=True),
    )

    def calcular_int(e):
        int_error.value = ""
        btn_ver_procedimiento.disabled = True
        try:
            func_str = int_func.value.strip() if int_func.value else ""
            if not func_str: raise ValueError("Ingresa una función válida.")
            
            def parse_lim(v_str, default):
                if not v_str: return default
                if "." not in v_str: return int(v_str)
                return float(v_str)
            a_val = parse_lim(int_a.value.strip(), 0)
            b_val = parse_lim(int_b.value.strip(), 1)
            
            area_num, error, func, expr, area_simbolica, res_exacto_latex = calcular_integral_definida(func_str, a_val, b_val)
            
            area_fmt = f"{int(round(area_num))}" if abs(area_num - round(area_num)) < 1e-9 else f"{area_num:.4f}"
            if area_simbolica is not None:
                v_frac = str(area_simbolica).replace("**", "^")
                if v_frac.endswith(".0000000000000"): v_frac = v_frac.replace(".0000000000000", "")
                if v_frac.endswith(".0"): v_frac = v_frac[:-2]
                int_res_area_frac.value = v_frac
                int_res_area_dec.value = f"≈ {area_fmt}"
            else:
                int_res_area_frac.value = area_fmt
                int_res_area_dec.value = ""
                
            int_res_err.value = f"Margen de error: ±{error:.2e}"
            
            fig = generar_figura_integral(func_str, a_val, b_val, area_num)
            buf = io.BytesIO()
            fig.savefig(buf, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf.seek(0)
            img_base64 = base64.b64encode(buf.read()).decode("utf-8")
            plt.close(fig)
            int_chart_container.content = ft.InteractiveViewer(
                content=ft.Image(src=f"data:image/png;base64,{img_base64}", fit="contain"),
                max_scale=5.0,
                min_scale=0.5,
                boundary_margin=ft.Margin.all(50)
            )
            int_chart_container.data = {"func_str": func_str, "a_val": a_val, "b_val": b_val, "area_num": area_num}
            int_chart_container.visible = True
            btn_interactivo_int.visible = True
            
            # Procedimiento Paso a Paso (LaTeX Image)
            fig_proc = generar_procedimiento_integral_imagen(expr, a_val, b_val, area_simbolica, area_num)
            buf_proc = io.BytesIO()
            fig_proc.savefig(buf_proc, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_proc.seek(0)
            img_proc_base64 = base64.b64encode(buf_proc.read()).decode("utf-8")
            plt.close(fig_proc)
            
            integral_steps_data.clear()
            integral_steps_data.extend([("Cálculo de la Integral", None, img_proc_base64)])
            
            int_placeholder_container.visible = False
            int_results_column.visible = True
            btn_ver_procedimiento.disabled = False
            
        except ValueError as ex:
            int_error.value = str(ex)
            int_chart_container.visible = False
            int_placeholder_container.visible = True
            int_results_column.visible = False
            btn_interactivo_int.visible = False
        except Exception as ex:
            int_error.value = f"Error: {str(ex)}"
            int_chart_container.visible = False
            int_placeholder_container.visible = True
            int_results_column.visible = False
            btn_interactivo_int.visible = False
            
        page.update()

    btn_calcular = ft.Button(
        "Calcular y Graficar", icon=ft.Icons.CALCULATE_OUTLINED,
        on_click=calcular_int, bgcolor="#2563EB", color=ft.Colors.WHITE,
        height=45, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)), on_hover=set_cursor, expand=1
    )

    view_integral = ft.Container(
        content=ft.Column([
            page_header("Integral Definida", "Cálculo analítico con evaluación de resultados exactos.", ft.Icons.AREA_CHART, "#2563EB"),
            
            ft.ResponsiveRow([
                # Columna Izquierda: Entradas
                panel(
                    ft.Column([
                        section_title("FUNCIÓN A INTEGRAR", "#1E293B"),
                        ft.Row([int_func]),
                        ft.Container(height=5),
                        ft.ResponsiveRow([
                            ft.Container(int_a, col={"xs": 12, "sm": 6}),
                            ft.Container(int_b, col={"xs": 12, "sm": 6}),
                        ], spacing=12, run_spacing=12),
                        btn_toggle_teclado,
                        teclado_virtual,
                        ft.Container(height=10),
                        ft.Row([btn_calcular]),
                        int_error,
                    ]), 
                    col={"xs": 12, "sm": 12, "md": 5, "lg": 5},
                    alignment=ft.Alignment(-1, -1)
                ),
                
                # Columna Derecha: Resultados
                ft.Container(
                    content=int_right_card,
                    col={"xs": 12, "sm": 12, "md": 7, "lg": 7}
                )
                
            ], vertical_alignment=ft.CrossAxisAlignment.START, spacing=24, run_spacing=24),
            
            ft.Container(height=15),
            
            panel(
                ft.Column([
                    int_chart_container,
                    ft.Row([btn_interactivo_int], alignment=ft.MainAxisAlignment.END)
                ]), 
            )
        ], scroll=ft.ScrollMode.HIDDEN),
        padding=40, expand=True, visible=False, alignment=ft.Alignment(-1, -1)
    )

    # ==========================================
    # VISTA 5: INTEGRACIÓN POR PARTES
    # ==========================================
    intp_u = ft.TextField(label="v = (ej. x)", expand=1, focused_border_color="#3B82F6", on_focus=set_foco, **input_style)
    intp_dv = ft.TextField(label="du = (ej. exp(x))", expand=1, focused_border_color="#3B82F6", on_focus=set_foco, **input_style)
    intp_error = ft.Text(color=ft.Colors.RED_600, weight=ft.FontWeight.W_500, size=13)
    
    intp_chart_container = ft.Container(visible=False, alignment=ft.Alignment(0, 0))
    intp_res_chart_container = ft.Container(visible=False, alignment=ft.Alignment(0, 0))
    intp_grafica_container = ft.Container(height=450, visible=False, alignment=ft.Alignment(0, 0))
    responsive_charts.append(intp_grafica_container)

    def abrir_grafica_intp_ampliada(e):
        if not hasattr(intp_grafica_container, 'data') or not intp_grafica_container.data: return
        dlg = ft.AlertDialog(
            modal=True,
            title=ft.Row([ft.Icon(ft.Icons.SHOW_CHART, color="#2563EB"), ft.Text("Gráfica Interactiva", weight=ft.FontWeight.W_700, size=16, color="#0F172A", expand=True)], spacing=8),
            content=ft.Container(
                width=dialog_width(800), height=dialog_height(500), padding=10,
                content=ft.InteractiveViewer(
                    content=ft.Image(src=f"data:image/png;base64,{intp_grafica_container.data}", fit="contain"),
                    max_scale=5.0, min_scale=0.5, boundary_margin=ft.Margin.all(50)
                )
            ),
            actions=[ft.TextButton("Cerrar", on_click=lambda ev: (setattr(dlg, 'open', False), ev.control.page.update()))],
            actions_alignment=ft.MainAxisAlignment.END, shape=ft.RoundedRectangleBorder(radius=16)
        )
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    btn_interactivo_intp = ft.Button(
        "Ampliar Gráfica", icon=ft.Icons.ZOOM_OUT_MAP, on_click=abrir_grafica_intp_ampliada,
        visible=False, height=35, bgcolor="#F8FAFC", color="#475569", elevation=0,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6), side=ft.BorderSide(1, "#E2E8F0"))
    )

    intp_placeholder_container = ft.Container(
        content=crear_placeholder(ft.Icons.CALL_SPLIT, "Sin Resultados", "Define v y du a la izquierda para calcular la integral por partes.", ft.Colors.BLUE_400),
        expand=True,
        alignment=ft.Alignment(0, 0)
    )
    
    def close_dlg_paso(e):
        dlg_paso_a_paso.open = False
        e.control.page.update()

    dlg_paso_a_paso = ft.AlertDialog(
        modal=True,
        title=ft.Row([
            ft.Icon(ft.Icons.RECEIPT_LONG, color="#6366F1"),
            ft.Text("Procedimiento Paso a Paso", weight=ft.FontWeight.W_700, size=16, color="#0F172A", expand=True),
        ], spacing=8),
        content=ft.Container(
            width=550, padding=0,
            content=ft.Column([intp_chart_container], tight=True, scroll=ft.ScrollMode.AUTO, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            alignment=ft.Alignment(0, 0)
        ),
        actions=[
            ft.TextButton("Cerrar", on_click=close_dlg_paso)
        ],
        actions_alignment=ft.MainAxisAlignment.END,
        shape=ft.RoundedRectangleBorder(radius=16)
    )

    def abrir_paso_a_paso(e):
        dlg_paso_a_paso.content.width = dialog_width(550)
        if dlg_paso_a_paso not in page.overlay: page.overlay.append(dlg_paso_a_paso)
        dlg_paso_a_paso.open = True
        page.update()

    btn_paso_a_paso = ft.Button(
        "Ver Procedimiento Paso a Paso", icon=ft.Icons.RECEIPT_LONG,
        on_click=abrir_paso_a_paso,
        expand=True, height=42, bgcolor="#FFFFFF", color="#2563EB",
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),
            side=ft.BorderSide(1, "#BFDBFE")
        ),
        on_hover=set_cursor
    )

    intp_results_column = ft.Column([
        ft.Row([
            ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE, color="#2563EB", size=20),
            ft.Text("RESULTADO FINAL", weight=ft.FontWeight.W_700, color="#64748B", size=12)
        ]),
        ft.Divider(color="#F1F5F9", height=8),
        intp_res_chart_container,
        ft.Container(height=20),
        ft.Row([btn_paso_a_paso])
    ], alignment=ft.MainAxisAlignment.START, spacing=6, tight=True, visible=False)

    intp_right_card = panel(
        ft.Column([
            intp_placeholder_container,
            intp_results_column
        ], expand=True, scroll=ft.ScrollMode.AUTO),
    )

    def calcular_int_partes(e):
        intp_error.value = ""
        try:
            u_str = intp_u.value.strip() if intp_u.value else ""
            dv_str = intp_dv.value.strip() if intp_dv.value else ""
            
            if not u_str or not dv_str:
                raise ValueError("Ingresa valores válidos para u y dv.")
                
            clasificacion_info, pasos, expr, x_sym, resultado_final, resultado_final_expr, _, _ = calcular_integral_por_partes(u_str, dv_str)
            
            fig_paso = generar_procedimiento_partes_imagen(clasificacion_info, pasos, expr, x_sym, None, None, None, None)
            buf_paso = io.BytesIO()
            fig_paso.savefig(buf_paso, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_paso.seek(0)
            img_paso_base64 = base64.b64encode(buf_paso.read()).decode("utf-8")
            plt.close(fig_paso)
            
            fig_res = generar_resultado_partes_imagen(expr, resultado_final, x_sym)
            buf_res = io.BytesIO()
            fig_res.savefig(buf_res, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_res.seek(0)
            img_res_base64 = base64.b64encode(buf_res.read()).decode("utf-8")
            plt.close(fig_res)
            
            intp_chart_container.content = ft.Image(src=f"data:image/png;base64,{img_paso_base64}", fit="contain")
            intp_chart_container.visible = True
            
            intp_res_chart_container.content = ft.Image(src=f"data:image/png;base64,{img_res_base64}", fit="contain")
            intp_res_chart_container.visible = True
            
            # Generate the new dynamic graph
            fig_graf = generar_grafica_partes(expr, resultado_final_expr, x_sym)
            buf_graf = io.BytesIO()
            fig_graf.savefig(buf_graf, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_graf.seek(0)
            img_graf_base64 = base64.b64encode(buf_graf.read()).decode("utf-8")
            plt.close(fig_graf)
            
            intp_grafica_container.content = ft.InteractiveViewer(
                content=ft.Image(src=f"data:image/png;base64,{img_graf_base64}", fit="contain"),
                max_scale=5.0, min_scale=0.5, boundary_margin=ft.Margin.all(50)
            )
            intp_grafica_container.data = img_graf_base64
            intp_grafica_container.visible = True
            btn_interactivo_intp.visible = True
            
            intp_placeholder_container.visible = False
            intp_results_column.visible = True
            
        except ValueError as ex:
            intp_error.value = str(ex)
            intp_chart_container.visible = False
            intp_placeholder_container.visible = True
            intp_results_column.visible = False
            intp_grafica_container.visible = False
            btn_interactivo_intp.visible = False
        except Exception as ex:
            intp_error.value = f"Error: {str(ex)}"
            intp_chart_container.visible = False
            intp_placeholder_container.visible = True
            intp_results_column.visible = False
            intp_grafica_container.visible = False
            btn_interactivo_intp.visible = False
            
        page.update()

    def btn_teclado_partes(text, append_val, color_bg="#F8FAFC", font_w=ft.FontWeight.NORMAL, expand=1):
        def on_click(e):
            tf = estado_teclado["activo"]
            if not tf: tf = intp_u
            if text == "DEL": tf.value = (tf.value or "")[:-1]
            elif text == "C": tf.value = ""
            else: tf.value = (tf.value or "") + append_val
            page.update()
            
        return ft.Button(
            text, 
            on_click=on_click, 
            bgcolor=color_bg, color="#0F172A", 
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6), padding=0),
            expand=expand, height=42, on_hover=set_cursor
        )

    teclado_virtual_partes = ft.Container(
        content=ft.Column([
            ft.Row([btn_teclado_partes("x", "x", "#E2E8F0", ft.FontWeight.BOLD), btn_teclado_partes("sin", "sin("), btn_teclado_partes("cos", "cos("), btn_teclado_partes("tan", "tan("), btn_teclado_partes("π", "pi", "#E2E8F0"), btn_teclado_partes("C", "C", "#FECDD3")], spacing=5),
            ft.Row([btn_teclado_partes("7", "7"), btn_teclado_partes("8", "8"), btn_teclado_partes("9", "9"), btn_teclado_partes("(", "("), btn_teclado_partes(")", ")"), btn_teclado_partes("DEL", "DEL", "#FECACA")], spacing=5),
            ft.Row([btn_teclado_partes("4", "4"), btn_teclado_partes("5", "5"), btn_teclado_partes("6", "6"), btn_teclado_partes("*", "*", "#E0E7FF"), btn_teclado_partes("/", "/", "#E0E7FF"), btn_teclado_partes("^", "**", "#E0E7FF")], spacing=5),
            ft.Row([btn_teclado_partes("1", "1"), btn_teclado_partes("2", "2"), btn_teclado_partes("3", "3"), btn_teclado_partes("+", "+", "#E0E7FF"), btn_teclado_partes("-", "-", "#E0E7FF"), btn_teclado_partes("e", "E", "#E2E8F0")], spacing=5),
            ft.Row([btn_teclado_partes("0", "0", expand=2), btn_teclado_partes(".", "."), btn_teclado_partes(",", ","), btn_teclado_partes("ln", "log("), btn_teclado_partes("√", "sqrt(")], spacing=5),
        ], spacing=6),
        padding=10, bgcolor="#FFFFFF", border_radius=12, border=ft.Border.all(1, "#E2E8F0"),
        visible=False
    )
    
    def toggle_teclado_partes(e):
        teclado_virtual_partes.visible = not teclado_virtual_partes.visible
        btn_toggle_teclado_partes.icon = ft.Icons.KEYBOARD_ARROW_UP if teclado_virtual_partes.visible else ft.Icons.KEYBOARD
        page.update()
        
    btn_toggle_teclado_partes = ft.TextButton("Teclado Matemático Inteligente", icon=ft.Icons.KEYBOARD, on_click=toggle_teclado_partes, style=ft.ButtonStyle(color="#2563EB"))

    btn_calcular_partes = ft.Button(
        "Calcular Integral por Partes", icon=ft.Icons.CALCULATE_OUTLINED,
        on_click=calcular_int_partes, bgcolor="#2563EB", color=ft.Colors.WHITE,
        height=45, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)), expand=1
    )

    view_integral_partes = ft.Container(
        content=ft.Column([
            page_header("Integración por Partes", "Cálculo analítico paso a paso seleccionando u y dv.", ft.Icons.CALL_SPLIT, "#2563EB"),
            
            ft.ResponsiveRow([
                # Columna Izquierda: Entradas
                panel(
                    ft.Column([
                        section_title("VALORES PARA LA FÓRMULA", "#1E293B"),
                        ft.Row([intp_u]),
                        ft.Row([intp_dv]),
                        btn_toggle_teclado_partes,
                        teclado_virtual_partes,
                        ft.Container(height=10),
                        ft.Row([btn_calcular_partes]),
                        intp_error,
                    ]), 
                    col={"xs": 12, "sm": 12, "md": 4, "lg": 4},
                    alignment=ft.Alignment(-1, -1)
                ),
                
                # Columna Derecha: Resultados
                ft.Container(
                    content=intp_right_card,
                    col={"xs": 12, "sm": 12, "md": 8, "lg": 8}
                )
                
            ], vertical_alignment=ft.CrossAxisAlignment.START, spacing=24, run_spacing=24),
            
            ft.Container(height=15),
            
            panel(
                ft.Column([
                    intp_grafica_container,
                    ft.Row([btn_interactivo_intp], alignment=ft.MainAxisAlignment.END)
                ]), 
            )
            
        ], scroll=ft.ScrollMode.HIDDEN),
        padding=40, expand=True, visible=False, alignment=ft.Alignment(-1, -1)
    )

    # VISTA 6: FRACCIONES PARCIALES 
    frac_expr = ft.TextField(label="Expresión a Integrar", expand=1, focused_border_color=ft.Colors.BLUE_500, **input_style)
    frac_error = ft.Text(color=ft.Colors.RED_600, weight=ft.FontWeight.W_500, size=13)

    frac_chart_container = ft.Container(visible=False, alignment=ft.Alignment(0, 0))
    frac_res_chart_container = ft.Container(visible=False, alignment=ft.Alignment(0, 0))
    frac_grafica_container = ft.Container(visible=False, alignment=ft.Alignment(0, 0))

    frac_placeholder_container = ft.Container(
        content=crear_placeholder(ft.Icons.PIE_CHART, "Sin Resultados", "Ingresa la expresión racional a integrar.", ft.Colors.BLUE_400),
        expand=True,
        alignment=ft.Alignment(0, 0)
    )
    
    def close_dlg_paso_frac(e):
        dlg_paso_a_paso_frac.open = False
        e.control.page.update()

    dlg_paso_a_paso_frac = ft.AlertDialog(
        modal=True,
        title=ft.Row([
            ft.Icon(ft.Icons.RECEIPT_LONG, color="#10B981"),
            ft.Text("Procedimiento Paso a Paso", weight=ft.FontWeight.W_700, size=16, color="#0F172A", expand=True),
        ], spacing=8),
        content=ft.Container(
            width=550, padding=0,
            content=ft.Column([frac_chart_container], tight=True, scroll=ft.ScrollMode.AUTO, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            alignment=ft.Alignment(0, 0)
        ),
        actions=[
            ft.TextButton("Cerrar", on_click=close_dlg_paso_frac)
        ],
        actions_alignment=ft.MainAxisAlignment.END,
        shape=ft.RoundedRectangleBorder(radius=16)
    )

    def abrir_paso_a_paso_frac(e):
        dlg_paso_a_paso_frac.content.width = dialog_width(550)
        if dlg_paso_a_paso_frac not in page.overlay: page.overlay.append(dlg_paso_a_paso_frac)
        dlg_paso_a_paso_frac.open = True
        page.update()

    btn_paso_a_paso_frac = ft.Button(
        "Ver Procedimiento Paso a Paso", icon=ft.Icons.RECEIPT_LONG,
        on_click=abrir_paso_a_paso_frac,
        expand=True, height=42, bgcolor="#FFFFFF", color="#10B981",
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),
            side=ft.BorderSide(1, "#A7F3D0")
        )
    )

    frac_results_column = ft.Column([
        ft.Row([
            ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE, color="#10B981", size=20),
            ft.Text("RESULTADO FINAL", weight=ft.FontWeight.W_700, color="#64748B", size=12)
        ]),
        ft.Divider(color="#F1F5F9", height=8),
        frac_res_chart_container,
        ft.Container(height=20),
        ft.Row([btn_paso_a_paso_frac])
    ], alignment=ft.MainAxisAlignment.START, spacing=6, tight=True, visible=False)

    frac_right_card = panel(
        ft.Column([
            frac_placeholder_container,
            frac_results_column
        ], expand=True, scroll=ft.ScrollMode.AUTO),
    )

    def calcular_int_frac(e):
        frac_error.value = ""
        try:
            expr_str = frac_expr.value.strip() if frac_expr.value else ""
            
            if not expr_str:
                raise ValueError("Ingresa una expresión válida.")
                
            pasos, expr, x_sym, resultado_final, _, _, _, _ = calcular_fracciones_parciales(expr_str)
            
            fig_paso = generar_procedimiento_fracciones_imagen(pasos, expr, x_sym, None, None, None, None, None)
            buf_paso = io.BytesIO()
            fig_paso.savefig(buf_paso, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_paso.seek(0)
            img_paso_base64 = base64.b64encode(buf_paso.read()).decode("utf-8")
            plt.close(fig_paso)
            
            fig_res = generar_resultado_fracciones_imagen(expr, resultado_final, x_sym)
            buf_res = io.BytesIO()
            fig_res.savefig(buf_res, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_res.seek(0)
            img_res_base64 = base64.b64encode(buf_res.read()).decode("utf-8")
            plt.close(fig_res)
            
            fig_graf = generar_figura_fracciones(expr, x_sym)
            buf_graf = io.BytesIO()
            fig_graf.savefig(buf_graf, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_graf.seek(0)
            img_graf_base64 = base64.b64encode(buf_graf.read()).decode("utf-8")
            plt.close(fig_graf)
            
            frac_chart_container.content = ft.Image(src=f"data:image/png;base64,{img_paso_base64}", fit="contain")
            frac_chart_container.visible = True
            
            frac_res_chart_container.content = ft.Image(src=f"data:image/png;base64,{img_res_base64}", fit="contain")
            frac_res_chart_container.visible = True
            
            frac_grafica_container.content = ft.Image(src=f"data:image/png;base64,{img_graf_base64}", fit="contain")
            frac_grafica_container.visible = True
            
            frac_placeholder_container.visible = False
            frac_results_column.visible = True
            
        except ValueError as ex:
            frac_error.value = str(ex)
            frac_chart_container.visible = False
            frac_placeholder_container.visible = True
            frac_results_column.visible = False
        except Exception as ex:
            frac_error.value = f"Error: {str(ex)}"
            frac_chart_container.visible = False
            frac_placeholder_container.visible = True
            frac_results_column.visible = False
            
        page.update()

    def btn_teclado_frac(text: str, append_val: Any, color_bg: Any = "#F8FAFC", font_w: Any = ft.FontWeight.NORMAL, expand: int = 1) -> Any:
        def on_click(e):
            tf = frac_expr
            if text == "DEL": tf.value = (tf.value or "")[:-1]
            elif text == "C": tf.value = ""
            else: tf.value = (tf.value or "") + append_val
            page.update()
            
        return ft.Button(
            text, 
            on_click=on_click, 
            bgcolor=color_bg, color="#0F172A", 
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6), padding=0),
            expand=expand, height=42
        )

    teclado_virtual_frac = ft.Container(
        content=ft.Column([
            ft.Row([btn_teclado_frac("x", "x", "#E2E8F0", ft.FontWeight.BOLD), btn_teclado_frac("sin", "sin("), btn_teclado_frac("cos", "cos("), btn_teclado_frac("tan", "tan("), btn_teclado_frac("π", "pi", "#E2E8F0"), btn_teclado_frac("C", "C", "#FECDD3")], spacing=5),
            ft.Row([btn_teclado_frac("7", "7"), btn_teclado_frac("8", "8"), btn_teclado_frac("9", "9"), btn_teclado_frac("(", "("), btn_teclado_frac(")", ")"), btn_teclado_frac("DEL", "DEL", "#FECACA")], spacing=5),
            ft.Row([btn_teclado_frac("4", "4"), btn_teclado_frac("5", "5"), btn_teclado_frac("6", "6"), btn_teclado_frac("*", "*", "#E0E7FF"), btn_teclado_frac("/", "/", "#E0E7FF"), btn_teclado_frac("^", "**", "#E0E7FF")], spacing=5),
            ft.Row([btn_teclado_frac("1", "1"), btn_teclado_frac("2", "2"), btn_teclado_frac("3", "3"), btn_teclado_frac("+", "+", "#E0E7FF"), btn_teclado_frac("-", "-", "#E0E7FF"), btn_teclado_frac("e", "E", "#E2E8F0")], spacing=5),
            ft.Row([btn_teclado_frac("0", "0", expand=2), btn_teclado_frac(".", "."), btn_teclado_frac(",", ","), btn_teclado_frac("ln", "log("), btn_teclado_frac("√", "sqrt(")], spacing=5),
        ], spacing=6),
        padding=10, bgcolor="#FFFFFF", border_radius=12, border=ft.Border.all(1, "#E2E8F0"),
        visible=False
    )
    
    def toggle_teclado_frac(e):
        teclado_virtual_frac.visible = not teclado_virtual_frac.visible
        btn_toggle_teclado_frac.icon = ft.Icons.KEYBOARD_ARROW_UP if teclado_virtual_frac.visible else ft.Icons.KEYBOARD
        page.update()
        
    btn_toggle_teclado_frac = ft.TextButton("Teclado Matemático", icon=ft.Icons.KEYBOARD, on_click=toggle_teclado_frac, style=ft.ButtonStyle(color="#10B981"))

    btn_calcular_frac = ft.Button(
        "Calcular Integral por Fracciones", icon=ft.Icons.CALCULATE_OUTLINED,
        on_click=calcular_int_frac, bgcolor="#10B981", color=ft.Colors.WHITE,
        height=45, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)), expand=1
    )

    view_fracciones_parciales = ft.Container(
        content=ft.Column([
            page_header("Fracciones Parciales", "Calcula integrales de funciones racionales usando fracciones parciales.", ft.Icons.PIE_CHART, "#10B981"),
            
            ft.ResponsiveRow([
                # Columna Izquierda: Entradas
                panel(
                    ft.Column([
                        section_title("FUNCIÓN RACIONAL", "#1E293B"),
                        ft.Row([frac_expr]),
                        btn_toggle_teclado_frac,
                        teclado_virtual_frac,
                        ft.Container(height=10),
                        ft.Row([btn_calcular_frac]),
                        frac_error,
                    ]), 
                    col={"xs": 12, "sm": 12, "md": 4, "lg": 4},
                    alignment=ft.Alignment(-1, -1)
                ),
                
                # Columna Derecha: Resultados
                ft.Container(
                    content=frac_right_card,
                    col={"xs": 12, "sm": 12, "md": 8, "lg": 8}
                )
                
            ], vertical_alignment=ft.CrossAxisAlignment.START, spacing=24, run_spacing=24),
            
            ft.Container(height=15),
            
            panel(
                ft.Column([
                    frac_grafica_container
                ]), 
            )
            
        ], scroll=ft.ScrollMode.HIDDEN),
        padding=40, expand=True, visible=False, alignment=ft.Alignment(-1, -1)
    )

    # VISTA 7: ÁLGEBRA LINEAL
    # Inputs Sistema 2x2
    alg_a1 = ft.TextField(label="x", width=56, focused_border_color="#EA580C", **input_style)
    alg_signo_1 = ft.Dropdown(options=[ft.dropdown.Option("+"), ft.dropdown.Option("-")], value="+", width=66, content_padding=8, border_color="#CBD5E1", focused_border_color="#EA580C", color="#1E293B", text_size=15)
    alg_b1 = ft.TextField(label="y", width=56, focused_border_color="#EA580C", **input_style)
    alg_c1 = ft.TextField(label="", width=56, focused_border_color="#EA580C", **input_style)
    
    alg_a2 = ft.TextField(label="x", width=56, focused_border_color="#EA580C", **input_style)
    alg_signo_2 = ft.Dropdown(options=[ft.dropdown.Option("+"), ft.dropdown.Option("-")], value="+", width=66, content_padding=8, border_color="#CBD5E1", focused_border_color="#EA580C", color="#1E293B", text_size=15)
    alg_b2 = ft.TextField(label="y", width=56, focused_border_color="#EA580C", **input_style)
    alg_c2 = ft.TextField(label="", width=56, focused_border_color="#EA580C", **input_style)

    alg_metodo_2x2 = ft.Dropdown(
        label="Método de Resolución",
        options=[
            ft.dropdown.Option("Sustitución"),
            ft.dropdown.Option("Igualación"),
            ft.dropdown.Option("Eliminación (Reducción)"),
            ft.dropdown.Option("Determinantes (Cramer)"),
        ],
        expand=True, border_color="#CBD5E1", border_radius=8,
        bgcolor="#FFFFFF", color="#1E293B", focused_border_color="#EA580C"
    )
    alg_metodo_2x2.value = "Sustitución"

    alg_error_2x2 = ft.Text(color=ft.Colors.RED_600, weight=ft.FontWeight.W_500, size=13)
    
    alg_2x2_grafica_container = ft.Container(visible=False, alignment=ft.Alignment(0, 0), height=450)
    responsive_charts.append(alg_2x2_grafica_container)
    
    def abrir_interactivo_alg_2x2(e):
        data = alg_2x2_grafica_container.data
        if data:
            # Recrea la gráfica y la muestra interactiva
            fig = cal_alg.generar_grafica_2x2(data["a1"], data["b1"], data["c1"], data["a2"], data["b2"], data["c2"], data["x"], data["y"])
            plt.show()

    btn_interactivo_alg_2x2 = ft.Button(
        "Abrir Gráfico Interactivo", icon=ft.Icons.OPEN_IN_NEW,
        on_click=abrir_interactivo_alg_2x2, visible=False,
        bgcolor="#EA580C", color=ft.Colors.WHITE
    )
    
    alg_2x2_res_x = ft.Text(size=20, weight=ft.FontWeight.W_800, color="#1E293B", selectable=True)
    alg_2x2_res_y = ft.Text(size=20, weight=ft.FontWeight.W_800, color="#1E293B", selectable=True)

    alg_2x2_placeholder = ft.Container(
        content=crear_placeholder(ft.Icons.GRID_4X4, "Esperando Datos", "Ingresa los coeficientes de ambas ecuaciones para resolver el sistema.", ft.Colors.ORANGE_400),
        expand=True,
        alignment=ft.Alignment(0, 0)
    )

    alg_2x2_steps_data = []

    def abrir_paso_alg_2x2(e):
        try:
            if not alg_2x2_steps_data: return
            def close_dlg_instance(ev):
                dlg.open = False
                ev.control.page.update()
                
            dlg = ft.AlertDialog(
                modal=True,
                title=ft.Row([
                    ft.Icon(ft.Icons.RECEIPT_LONG, color="#EA580C"),
                    ft.Text("Procedimiento Paso a Paso", weight=ft.FontWeight.W_700, size=16, color="#0F172A", expand=True),
                ], spacing=8),
                content=ft.Container(
                    width=dialog_width(550), padding=0,
                    content=ft.Column([build_steps_list(alg_2x2_steps_data, ft.Colors.ORANGE_600, step_pad=5)], tight=True, scroll=ft.ScrollMode.AUTO)
                ),
                actions=[
                    ft.TextButton("Cerrar", on_click=close_dlg_instance)
                ],
                actions_alignment=ft.MainAxisAlignment.END,
                shape=ft.RoundedRectangleBorder(radius=16)
            )
            if dlg not in e.control.page.overlay: e.control.page.overlay.append(dlg)
            dlg.open = True
            e.control.page.update()
        except Exception as ex:
            alg_error_2x2.value = f"Error abriendo paso a paso: {str(ex)}"
            e.control.page.update()

    btn_paso_alg_2x2 = ft.Button(
        "Ver Procedimiento Paso a Paso", icon=ft.Icons.RECEIPT_LONG,
        on_click=abrir_paso_alg_2x2,
        expand=True, height=42, bgcolor="#FFFFFF", color="#EA580C",
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8), side=ft.BorderSide(1, "#FDBA74"))
    )

    alg_2x2_results_column = ft.Column([
        ft.Row([
            ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE, color="#EA580C", size=20),
            ft.Text("RESULTADO FINAL", weight=ft.FontWeight.W_700, color="#64748B", size=12)
        ]),
        ft.Divider(color="#F1F5F9", height=8),
        ft.Row([alg_2x2_res_x, ft.Text("     "), alg_2x2_res_y], wrap=True, run_spacing=6),
        ft.Container(height=20),
        ft.Row([btn_paso_alg_2x2])
    ], alignment=ft.MainAxisAlignment.START, spacing=6, tight=True, visible=False)

    alg_2x2_right_card = panel(
        ft.Column([
            alg_2x2_placeholder,
            alg_2x2_results_column
        ], expand=True, scroll=ft.ScrollMode.AUTO),
    )

    import modules.CalcularAlgebra2x2 as cal_alg

    def calcular_alg_2x2(e):
        alg_error_2x2.value = ""
        try:
            def get_coef(tf):
                v = tf.value.strip()
                if not v: raise ValueError(f"Faltan coeficientes por rellenar.")
                try: return float(v)
                except ValueError: raise ValueError(f"Entrada inválida. Asegúrate de ingresar números.")
                
            a1, b1, c1 = get_coef(alg_a1), get_coef(alg_b1), get_coef(alg_c1)
            a2, b2, c2 = get_coef(alg_a2), get_coef(alg_b2), get_coef(alg_c2)
            
            if alg_signo_1.value == "-": b1 = -b1
            if alg_signo_2.value == "-": b2 = -b2
            
            metodo = alg_metodo_2x2.value
            if metodo == "Sustitución":
                x, y, _, latex_pasos = cal_alg.resolver_2x2_sustitucion(a1, b1, c1, a2, b2, c2)
            elif metodo == "Igualación":
                x, y, _, latex_pasos = cal_alg.resolver_2x2_igualacion(a1, b1, c1, a2, b2, c2)
            elif metodo == "Eliminación (Reducción)":
                x, y, _, latex_pasos = cal_alg.resolver_2x2_eliminacion(a1, b1, c1, a2, b2, c2)
            else:
                x, y, _, latex_pasos = cal_alg.resolver_2x2_cramer(a1, b1, c1, a2, b2, c2)
                
            alg_2x2_res_x.value = f"x = {format_val(x)}"
            alg_2x2_res_y.value = f"y = {format_val(y)}"

            fig_paso = cal_alg.generar_procedimiento_2x2_imagen(latex_pasos)
            buf_paso = io.BytesIO()
            fig_paso.savefig(buf_paso, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_paso.seek(0)
            img_paso_base64 = base64.b64encode(buf_paso.read()).decode("utf-8")
            plt.close(fig_paso)

            alg_2x2_steps_data.clear()
            alg_2x2_steps_data.extend([("Resolución del Sistema 2x2", None, img_paso_base64)])
            btn_paso_alg_2x2.disabled = False
            
            fig_graf = cal_alg.generar_grafica_2x2(a1, b1, c1, a2, b2, c2, x, y)
            buf_graf = io.BytesIO()
            fig_graf.savefig(buf_graf, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_graf.seek(0)
            img_graf_base64 = base64.b64encode(buf_graf.read()).decode("utf-8")
            plt.close(fig_graf)

            alg_2x2_grafica_container.content = ft.InteractiveViewer(
                content=ft.Image(src=f"data:image/png;base64,{img_graf_base64}", fit="contain"),
                max_scale=5.0,
                min_scale=0.5,
                boundary_margin=ft.Margin.all(50)
            )
            alg_2x2_grafica_container.data = {"a1": a1, "b1": b1, "c1": c1, "a2": a2, "b2": b2, "c2": c2, "x": x, "y": y}
            alg_2x2_grafica_container.visible = True
            btn_interactivo_alg_2x2.visible = True

            alg_2x2_placeholder.visible = False
            alg_2x2_results_column.visible = True

        except ValueError as ex:
            alg_error_2x2.value = str(ex)
            alg_2x2_grafica_container.visible = False
            btn_interactivo_alg_2x2.visible = False
            alg_2x2_placeholder.visible = True
            alg_2x2_results_column.visible = False
        except Exception as ex:
            alg_error_2x2.value = f"Error inesperado: {str(ex)}"
            alg_2x2_steps_data.clear()
            btn_paso_alg_2x2.disabled = True
            alg_2x2_grafica_container.visible = False
            btn_interactivo_alg_2x2.visible = False
            alg_2x2_placeholder.visible = True
            alg_2x2_results_column.visible = False

        page.update()

    btn_calcular_alg_2x2 = ft.Button(
        "Calcular Sistema 2x2", icon=ft.Icons.CALCULATE_OUTLINED,
        on_click=calcular_alg_2x2, bgcolor="#EA580C", color=ft.Colors.WHITE,
        height=45, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)), expand=1
    )

    alg_2x2_content = ft.Container(
        content=ft.Column([
            ft.ResponsiveRow([
                panel(
                    ft.Column([
                        section_title("MÉTODO 2x2", "#EA580C"),
                        ft.Row([alg_metodo_2x2]),
                        ft.Container(height=10),
                        ft.Text("Ecuación 1", weight=ft.FontWeight.BOLD, color="#64748B", size=13),
                        ft.Row([alg_a1, alg_signo_1, alg_b1, ft.Text("=", size=18), alg_c1], spacing=5, wrap=True, run_spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                        ft.Container(height=5),
                        ft.Text("Ecuación 2", weight=ft.FontWeight.BOLD, color="#64748B", size=13),
                        ft.Row([alg_a2, alg_signo_2, alg_b2, ft.Text("=", size=18), alg_c2], spacing=5, wrap=True, run_spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                        ft.Container(height=15),
                        ft.Row([btn_calcular_alg_2x2]),
                        alg_error_2x2,
                    ]), 
                    col={"xs": 12, "sm": 12, "md": 4, "lg": 4},
                    alignment=ft.Alignment(-1, -1)
                ),
                ft.Container(
                    content=alg_2x2_right_card,
                    col={"xs": 12, "sm": 12, "md": 8, "lg": 8}
                )
            ], vertical_alignment=ft.CrossAxisAlignment.START, spacing=24, run_spacing=24),
            
            ft.Container(height=15),
            
            panel(
                ft.Column([
                    section_title("PLANO CARTESIANO", "#EA580C"),
                    ft.Text("Usa el scroll para acercar la gráfica, o abre el visor interactivo avanzado.", color="#64748B", size=13),
                    alg_2x2_grafica_container,
                    ft.Row([btn_interactivo_alg_2x2], alignment=ft.MainAxisAlignment.END)
                ]), 
                width=float("inf")
            )
        ]),
        expand=True
    )

    alg3_a1 = ft.TextField(label="x", width=56, focused_border_color="#EA580C", **input_style)
    alg3_signo_b1 = ft.Dropdown(options=[ft.dropdown.Option("+"), ft.dropdown.Option("-")], value="+", width=66, content_padding=8, border_color="#CBD5E1", focused_border_color="#EA580C", color="#1E293B", text_size=15)
    alg3_b1 = ft.TextField(label="y", width=56, focused_border_color="#EA580C", **input_style)
    alg3_signo_c1 = ft.Dropdown(options=[ft.dropdown.Option("+"), ft.dropdown.Option("-")], value="+", width=66, content_padding=8, border_color="#CBD5E1", focused_border_color="#EA580C", color="#1E293B", text_size=15)
    alg3_c1 = ft.TextField(label="z", width=56, focused_border_color="#EA580C", **input_style)
    alg3_d1 = ft.TextField(label="", width=56, focused_border_color="#EA580C", **input_style)

    alg3_a2 = ft.TextField(label="x", width=56, focused_border_color="#EA580C", **input_style)
    alg3_signo_b2 = ft.Dropdown(options=[ft.dropdown.Option("+"), ft.dropdown.Option("-")], value="+", width=66, content_padding=8, border_color="#CBD5E1", focused_border_color="#EA580C", color="#1E293B", text_size=15)
    alg3_b2 = ft.TextField(label="y", width=56, focused_border_color="#EA580C", **input_style)
    alg3_signo_c2 = ft.Dropdown(options=[ft.dropdown.Option("+"), ft.dropdown.Option("-")], value="+", width=66, content_padding=8, border_color="#CBD5E1", focused_border_color="#EA580C", color="#1E293B", text_size=15)
    alg3_c2 = ft.TextField(label="z", width=56, focused_border_color="#EA580C", **input_style)
    alg3_d2 = ft.TextField(label="", width=56, focused_border_color="#EA580C", **input_style)

    alg3_a3 = ft.TextField(label="x", width=56, focused_border_color="#EA580C", **input_style)
    alg3_signo_b3 = ft.Dropdown(options=[ft.dropdown.Option("+"), ft.dropdown.Option("-")], value="+", width=66, content_padding=8, border_color="#CBD5E1", focused_border_color="#EA580C", color="#1E293B", text_size=15)
    alg3_b3 = ft.TextField(label="y", width=56, focused_border_color="#EA580C", **input_style)
    alg3_signo_c3 = ft.Dropdown(options=[ft.dropdown.Option("+"), ft.dropdown.Option("-")], value="+", width=66, content_padding=8, border_color="#CBD5E1", focused_border_color="#EA580C", color="#1E293B", text_size=15)
    alg3_c3 = ft.TextField(label="z", width=56, focused_border_color="#EA580C", **input_style)
    alg3_d3 = ft.TextField(label="", width=56, focused_border_color="#EA580C", **input_style)

    alg_metodo_3x3 = ft.Dropdown(
        label="Método de Resolución",
        options=[
            ft.dropdown.Option("Determinantes (Cramer)"),
            ft.dropdown.Option("Sustitución"),
            ft.dropdown.Option("Igualación"),
            ft.dropdown.Option("Eliminación (Reducción)"),
        ],
        expand=True, border_color="#CBD5E1", border_radius=8,
        bgcolor="#FFFFFF", color="#1E293B", focused_border_color="#EA580C"
    )
    alg_metodo_3x3.value = "Determinantes (Cramer)"

    alg_error_3x3 = ft.Text(color=ft.Colors.RED_600, weight=ft.FontWeight.W_500, size=13)
    
    alg_3x3_grafica_container = ft.Container(visible=False, alignment=ft.Alignment(0, 0), height=450)
    responsive_charts.append(alg_3x3_grafica_container)
    
    def abrir_interactivo_alg_3x3(e):
        data = alg_3x3_grafica_container.data
        if data:
            fig = cal_alg3.generar_grafica_3x3(
                data["a1"], data["b1"], data["c1"], data["d1"],
                data["a2"], data["b2"], data["c2"], data["d2"],
                data["a3"], data["b3"], data["c3"], data["d3"],
                data["x"], data["y"], data["z"]
            )
            plt.show()

    btn_interactivo_alg_3x3 = ft.Button(
        "Abrir Gráfico Interactivo 3D", icon=ft.Icons.OPEN_IN_NEW,
        on_click=abrir_interactivo_alg_3x3, visible=False,
        bgcolor="#EA580C", color=ft.Colors.WHITE
    )
    
    alg_3x3_res_x = ft.Text(size=18, weight=ft.FontWeight.W_800, color="#1E293B", selectable=True)
    alg_3x3_res_y = ft.Text(size=18, weight=ft.FontWeight.W_800, color="#1E293B", selectable=True)
    alg_3x3_res_z = ft.Text(size=18, weight=ft.FontWeight.W_800, color="#1E293B", selectable=True)

    alg_3x3_placeholder = ft.Container(
        content=crear_placeholder(ft.Icons.GRID_3X3, "Esperando Datos", "Ingresa los coeficientes para resolver el sistema 3x3 por Cramer.", ft.Colors.ORANGE_400),
        expand=True,
        alignment=ft.Alignment(0, 0)
    )

    alg_3x3_steps_data = []

    def abrir_paso_alg_3x3(e):
        try:
            if not alg_3x3_steps_data: return
            def close_dlg_instance(ev):
                dlg.open = False
                ev.control.page.update()
                
            dlg = ft.AlertDialog(
                modal=True,
                title=ft.Row([
                    ft.Icon(ft.Icons.RECEIPT_LONG, color="#EA580C"),
                    ft.Text("Procedimiento Paso a Paso (Cramer)", weight=ft.FontWeight.W_700, size=16, color="#0F172A", expand=True),
                ], spacing=8),
                content=ft.Container(
                    width=dialog_width(550), padding=ft.Padding(0, 0, 0, 15),
                    content=ft.Column([build_steps_list(alg_3x3_steps_data, ft.Colors.ORANGE_600, step_pad=5)], tight=True, scroll=ft.ScrollMode.AUTO)
                ),
                actions=[
                    ft.TextButton("Cerrar", on_click=close_dlg_instance)
                ],
                actions_alignment=ft.MainAxisAlignment.END,
                shape=ft.RoundedRectangleBorder(radius=16)
            )
            if dlg not in e.control.page.overlay: e.control.page.overlay.append(dlg)
            dlg.open = True
            e.control.page.update()
        except Exception as ex:
            alg_error_3x3.value = f"Error abriendo paso a paso: {str(ex)}"
            e.control.page.update()

    btn_paso_alg_3x3 = ft.Button(
        "Ver Procedimiento Paso a Paso", icon=ft.Icons.RECEIPT_LONG,
        on_click=abrir_paso_alg_3x3,
        expand=True, height=42, bgcolor="#FFFFFF", color="#EA580C",
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8), side=ft.BorderSide(1, "#FDBA74"))
    )

    alg_3x3_results_column = ft.Column([
        ft.Row([
            ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE, color="#EA580C", size=20),
            ft.Text("RESULTADO FINAL", weight=ft.FontWeight.W_700, color="#64748B", size=12)
        ]),
        ft.Divider(color="#F1F5F9", height=8),
        ft.Row([alg_3x3_res_x, ft.Text("   "), alg_3x3_res_y, ft.Text("   "), alg_3x3_res_z], wrap=True, run_spacing=6),
        ft.Container(height=20),
        ft.Row([btn_paso_alg_3x3], alignment=ft.MainAxisAlignment.CENTER)
    ], alignment=ft.MainAxisAlignment.START, spacing=6, tight=True, visible=False)

    alg_3x3_right_card = panel(
        ft.Column([
            alg_3x3_placeholder,
            alg_3x3_results_column
        ], expand=True, scroll=ft.ScrollMode.AUTO),
    )

    import modules.CalcularAlgebra3x3 as cal_alg3

    def calcular_alg_3x3(e):
        alg_error_3x3.value = ""
        try:
            def get_coef(tf):
                v = tf.value.strip()
                if not v: raise ValueError(f"Faltan coeficientes por rellenar.")
                try: return float(v)
                except ValueError: raise ValueError(f"Entrada inválida. Asegúrate de ingresar números.")
                
            a1, b1, c1, d1 = get_coef(alg3_a1), get_coef(alg3_b1), get_coef(alg3_c1), get_coef(alg3_d1)
            a2, b2, c2, d2 = get_coef(alg3_a2), get_coef(alg3_b2), get_coef(alg3_c2), get_coef(alg3_d2)
            a3, b3, c3, d3 = get_coef(alg3_a3), get_coef(alg3_b3), get_coef(alg3_c3), get_coef(alg3_d3)
            
            if alg3_signo_b1.value == "-": b1 = -b1
            if alg3_signo_c1.value == "-": c1 = -c1
            
            if alg3_signo_b2.value == "-": b2 = -b2
            if alg3_signo_c2.value == "-": c2 = -c2
            
            if alg3_signo_b3.value == "-": b3 = -b3
            if alg3_signo_c3.value == "-": c3 = -c3
            
            metodo_3x3 = alg_metodo_3x3.value
            if metodo_3x3 == "Sustitución":
                x, y, z, latex_pasos = cal_alg3.resolver_3x3_sustitucion(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3)
            elif metodo_3x3 == "Igualación":
                x, y, z, latex_pasos = cal_alg3.resolver_3x3_igualacion(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3)
            elif metodo_3x3 == "Eliminación (Reducción)":
                x, y, z, latex_pasos = cal_alg3.resolver_3x3_eliminacion(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3)
            else:
                x, y, z, latex_pasos = cal_alg3.resolver_3x3_cramer(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3)
                
            alg_3x3_res_x.value = f"x = {format_val(x)}"
            alg_3x3_res_y.value = f"y = {format_val(y)}"
            alg_3x3_res_z.value = f"z = {format_val(z)}"

            fig_paso = cal_alg3.generar_procedimiento_3x3_imagen(latex_pasos)
            buf_paso = io.BytesIO()
            fig_paso.savefig(buf_paso, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_paso.seek(0)
            img_paso_base64 = base64.b64encode(buf_paso.read()).decode("utf-8")
            plt.close(fig_paso)

            alg_3x3_steps_data.clear()
            alg_3x3_steps_data.extend([("Resolución del Sistema 3x3", None, img_paso_base64)])
            btn_paso_alg_3x3.disabled = False
            
            fig_graf = cal_alg3.generar_grafica_3x3(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3, x, y, z)
            buf_graf = io.BytesIO()
            fig_graf.savefig(buf_graf, format="png", bbox_inches='tight', transparent=True, dpi=300)
            buf_graf.seek(0)
            img_graf_base64 = base64.b64encode(buf_graf.read()).decode("utf-8")
            plt.close(fig_graf)

            alg_3x3_grafica_container.content = ft.InteractiveViewer(
                content=ft.Image(src=f"data:image/png;base64,{img_graf_base64}", fit="contain"),
                max_scale=5.0,
                min_scale=0.5,
                boundary_margin=ft.Margin.all(50)
            )
            alg_3x3_grafica_container.data = {
                "a1": a1, "b1": b1, "c1": c1, "d1": d1,
                "a2": a2, "b2": b2, "c2": c2, "d2": d2,
                "a3": a3, "b3": b3, "c3": c3, "d3": d3,
                "x": x, "y": y, "z": z
            }
            alg_3x3_grafica_container.visible = True
            btn_interactivo_alg_3x3.visible = True
            
            alg_3x3_placeholder.visible = False
            alg_3x3_results_column.visible = True

        except ValueError as ex:
            alg_error_3x3.value = str(ex)
            alg_3x3_grafica_container.visible = False
            btn_interactivo_alg_3x3.visible = False
            alg_3x3_placeholder.visible = True
            alg_3x3_results_column.visible = False
        except Exception as ex:
            alg_error_3x3.value = f"Error inesperado: {str(ex)}"
            alg_3x3_steps_data.clear()
            btn_paso_alg_3x3.disabled = True
            alg_3x3_grafica_container.visible = False
            btn_interactivo_alg_3x3.visible = False
            alg_3x3_placeholder.visible = True
            alg_3x3_results_column.visible = False

        page.update()

    btn_calcular_alg_3x3 = ft.Button(
        "Calcular Sistema 3x3", icon=ft.Icons.CALCULATE_OUTLINED,
        on_click=calcular_alg_3x3, bgcolor="#EA580C", color=ft.Colors.WHITE,
        height=45, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)), expand=1
    )
    #Para generar el grafico del sistema 3x3
    
    
    alg_3x3_content = ft.Container(
        content=ft.Column([
            ft.ResponsiveRow([
                panel(
                    ft.Column([
                        section_title("MÉTODO 3x3", "#EA580C"),
                        ft.Row([alg_metodo_3x3]),
                        ft.Container(height=10),
                        ft.Text("Ecuación 1", weight=ft.FontWeight.BOLD, color="#64748B", size=13),
                        ft.Row([alg3_a1, alg3_signo_b1, alg3_b1, alg3_signo_c1, alg3_c1, ft.Text("=", size=18), alg3_d1], spacing=5, wrap=True, run_spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                        ft.Container(height=5),
                        ft.Text("Ecuación 2", weight=ft.FontWeight.BOLD, color="#64748B", size=13),
                        ft.Row([alg3_a2, alg3_signo_b2, alg3_b2, alg3_signo_c2, alg3_c2, ft.Text("=", size=18), alg3_d2], spacing=5, wrap=True, run_spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                        ft.Container(height=5),
                        ft.Text("Ecuación 3", weight=ft.FontWeight.BOLD, color="#64748B", size=13),
                        ft.Row([alg3_a3, alg3_signo_b3, alg3_b3, alg3_signo_c3, alg3_c3, ft.Text("=", size=18), alg3_d3], spacing=5, wrap=True, run_spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                        ft.Container(height=15),
                        ft.Row([btn_calcular_alg_3x3]),
                        alg_error_3x3,
                    ]), 
                    col={"xs": 12, "sm": 12, "md": 6, "lg": 6},
                    alignment=ft.Alignment(-1, -1)
                ),
                ft.Container(
                    content=alg_3x3_right_card,
                    col={"xs": 12, "sm": 12, "md": 6, "lg": 6}
                )
            ], vertical_alignment=ft.CrossAxisAlignment.START, spacing=24, run_spacing=24),
            
            ft.Container(height=15),
            
            panel(
                ft.Column([
                    section_title("PLANO CARTESIANO 3D", "#EA580C"),
                    ft.Text("Visualización de la intersección de los tres planos en el espacio.", color="#64748B", size=13),
                    alg_3x3_grafica_container,
                    ft.Row([btn_interactivo_alg_3x3], alignment=ft.MainAxisAlignment.END)
                ]), 
            )
        ]),
        expand=True,
        visible=False
    )

    def select_2x2(e):
        alg_2x2_content.visible = True
        alg_3x3_content.visible = False
        btn_alg_2x2.bgcolor = "#EA580C"
        btn_alg_2x2.color = ft.Colors.WHITE
        btn_alg_3x3.bgcolor = "#F1F5F9"
        btn_alg_3x3.color = "#64748B"
        page.update()

    def select_3x3(e):
        alg_2x2_content.visible = False
        alg_3x3_content.visible = True
        btn_alg_3x3.bgcolor = "#EA580C"
        btn_alg_3x3.color = ft.Colors.WHITE
        btn_alg_2x2.bgcolor = "#F1F5F9"
        btn_alg_2x2.color = "#64748B"
        page.update()

    btn_alg_2x2 = ft.Button("Método 2x2", icon=ft.Icons.LOOKS_TWO, on_click=select_2x2, bgcolor="#EA580C", color=ft.Colors.WHITE, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)), height=45)
    btn_alg_3x3 = ft.Button("Método 3x3", icon=ft.Icons.LOOKS_3, on_click=select_3x3, bgcolor="#F1F5F9", color="#64748B", style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)), height=45)

    view_algebra = ft.Container(
        content=ft.Column([
            page_header("Álgebra Lineal", "Resolución de sistemas de ecuaciones lineales.", ft.Icons.ACCOUNT_TREE, "#EA580C"),
            ft.Row([btn_alg_2x2, btn_alg_3x3], spacing=15, wrap=True, run_spacing=10),
            ft.Divider(color="transparent", height=10),
            alg_2x2_content,
            alg_3x3_content
        ], expand=True, scroll=ft.ScrollMode.HIDDEN),
        padding=40, expand=True, visible=False, alignment=ft.Alignment(-1, -1)
    )

    # NAVEGACIÓN Y LAYOUT GENERAL (RESPONSIVE)
    nav_items = [
        (ft.Icons.CHANGE_HISTORY, "Trigonometría"),
        (ft.Icons.SHAPE_LINE, "Geometría"),
        (ft.Icons.SHOW_CHART, "Pendiente"),
        (ft.Icons.AREA_CHART, "Integrales"),
        (ft.Icons.CALL_SPLIT, "Int. por Partes"),
        (ft.Icons.PIE_CHART, "Fracciones Parc."),
        (ft.Icons.ACCOUNT_TREE, "Álgebra Lineal"),
    ]
    all_views = [
        view_trigonometria,
        view_figuras,
        view_pendiente,
        view_integral,
        view_integral_partes,
        view_fracciones_parciales,
        view_algebra,
    ]

    mobile_header_icon = ft.Icon(nav_items[0][0], color="#2563EB", size=22)
    mobile_header_title = ft.Text(nav_items[0][1], size=16, weight=ft.FontWeight.W_700, color="#0F172A", expand=True)
    mobile_menu_icon = ft.Icon(ft.Icons.MENU, color="#334155", size=22)
    mobile_menu_items = []
    mobile_menu_list = ft.Column(spacing=4)
    mobile_menu_wrapper = ft.Container(
        content=mobile_menu_list,
        padding=ft.Padding.only(left=8, right=8, bottom=8),
        visible=False,
    )

    def select_view(idx, collapse_mobile=True):
        for i, view in enumerate(all_views):
            view.visible = (i == idx)
        nav_rail.selected_index = idx
        mobile_header_icon.icon = nav_items[idx][0]
        mobile_header_title.value = nav_items[idx][1]
        for i, item_btn in enumerate(mobile_menu_items):
            is_active = (i == idx)
            item_btn.bgcolor = "#E0E7FF" if is_active else "transparent"
            item_row = item_btn.content
            item_row.controls[0].color = "#2563EB" if is_active else "#64748B"
            item_row.controls[1].color = "#1E40AF" if is_active else "#334155"
            item_row.controls[1].weight = ft.FontWeight.W_700 if is_active else ft.FontWeight.W_500
        if collapse_mobile:
            mobile_menu_wrapper.visible = False
            mobile_menu_icon.icon = ft.Icons.MENU
        page.update()

    def on_nav_change(e):
        select_view(e.control.selected_index, collapse_mobile=False)

    def toggle_mobile_menu(e):
        mobile_menu_wrapper.visible = not mobile_menu_wrapper.visible
        mobile_menu_icon.icon = ft.Icons.CLOSE if mobile_menu_wrapper.visible else ft.Icons.MENU
        page.update()

    for idx, (icon_name, label) in enumerate(nav_items):
        is_active = (idx == 0)
        item_container = ft.Container(
            content=ft.Row(
                [
                    ft.Icon(icon_name, size=20, color="#2563EB" if is_active else "#64748B"),
                    ft.Text(
                        label,
                        size=14,
                        color="#1E40AF" if is_active else "#334155",
                        weight=ft.FontWeight.W_700 if is_active else ft.FontWeight.W_500,
                    ),
                ],
                spacing=12,
            ),
            padding=ft.Padding.symmetric(horizontal=14, vertical=10),
            border_radius=8,
            bgcolor="#E0E7FF" if is_active else "transparent",
            on_click=lambda e, i=idx: select_view(i, collapse_mobile=True),
        )
        mobile_menu_items.append(item_container)
        mobile_menu_list.controls.append(item_container)

    mobile_header = ft.Container(
        content=ft.Row(
            [
                mobile_header_icon,
                mobile_header_title,
                ft.Container(
                    content=mobile_menu_icon,
                    padding=6,
                    border_radius=8,
                    bgcolor="#F1F5F9",
                ),
            ],
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.symmetric(horizontal=16, vertical=10),
        on_click=toggle_mobile_menu,
    )

    mobile_nav_bar = ft.Container(
        content=ft.Column(
            [
                mobile_header,
                mobile_menu_wrapper,
            ],
            spacing=0,
        ),
        bgcolor="#FFFFFF",
        border=ft.Border.only(bottom=ft.BorderSide(1, "#E2E8F0")),
        visible=False,
    )

    nav_rail = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.ALL,
        min_width=100,
        min_extended_width=200,
        group_alignment=-0.95,
        bgcolor="#FFFFFF",
        indicator_color="#E0E7FF",
        destinations=[
            ft.NavigationRailDestination(icon=icon_name, label=label)
            for icon_name, label in nav_items
        ],
        on_change=on_nav_change
    )
    nav_divider = ft.VerticalDivider(width=1, color="#E2E8F0")

    def update_responsive_layout(e=None):
        w = getattr(e, "width", None) or page.width
        is_mobile = bool(w and w < 768)
        is_compact = bool(w and w < 480)
        nav_rail.visible = not is_mobile
        nav_divider.visible = not is_mobile
        mobile_nav_bar.visible = is_mobile
        if not is_mobile:
            mobile_menu_wrapper.visible = False
            mobile_menu_icon.icon = ft.Icons.MENU
        view_pad = 12 if is_compact else (20 if is_mobile else 40)
        card_pad = 14 if is_compact else (20 if is_mobile else 30)
        chart_h = 260 if is_compact else (340 if is_mobile else 450)
        title_size = 22 if is_compact else (26 if is_mobile else 32)
        for view in all_views:
            view.padding = view_pad
        for card in responsive_cards:
            card.padding = card_pad
        for chart in responsive_charts:
            chart.height = chart_h
        for title_txt in responsive_titles:
            title_txt.size = title_size
        if e is not None:
            page.update()

    page.on_resize = update_responsive_layout
    update_responsive_layout()

    page.add(
        ft.Column(
            [
                mobile_nav_bar,
                ft.Row(
                    [
                        nav_rail,
                        nav_divider,
                        *all_views,
                    ],
                    expand=True,
                    spacing=0,
                ),
            ],
            expand=True,
            spacing=0,
        )
    )

if __name__ == '__main__':
    ft.run(main)
