import matplotlib.pyplot as plt
import numpy as np
from fractions import Fraction

def format_frac(val):
    if val.denominator == 1:
        return str(val.numerator)
    return f"{val.numerator}/{val.denominator}"

def format_frac_latex(val):
    if val.denominator == 1:
        return str(val.numerator)
    if val.numerator < 0:
        return f"-\\frac{{{abs(val.numerator)}}}{{{val.denominator}}}"
    return f"\\frac{{{val.numerator}}}{{{val.denominator}}}"
    
def format_dec(val):
    v = float(val)
    if v.is_integer():
        return str(int(v))
    return f"{v:.2f}"

def fmt_term_latex(val, var_name, force_sign=False):
    if val == 0:
        return ""
    
    sign = ""
    if val > 0 and force_sign:
        sign = "+ "
    elif val < 0:
        sign = "- "
        if not force_sign:
            sign = "-"
            
    abs_val = abs(val)
    if abs_val == 1:
        str_val = ""
    else:
        str_val = format_frac_latex(abs_val)
        
    return f"{sign}{str_val}{var_name}"

def fmt_expr_latex(c, b_coef, var_name):
    term_b = fmt_term_latex(-b_coef, var_name, force_sign=True)
    if c == 0:
        if term_b.startswith("+ "): return term_b[2:]
        if term_b.startswith("- "): return "-" + term_b[2:]
        return term_b
    return f"{format_frac_latex(c)} {term_b}"

def fmt_eq_latex(a, b, c):
    term_a = fmt_term_latex(a, "x", force_sign=False)
    term_b = fmt_term_latex(b, "y", force_sign=True) if a != 0 else fmt_term_latex(b, "y", force_sign=False)
    
    if term_a == "" and term_b.startswith('+ '):
        term_b = term_b[2:]
        
    left = f"{term_a} {term_b}".strip()
    if not left: left = "0"
    return f"{left} = {format_frac_latex(c)}"

def resolver_2x2_sustitucion(a1, b1, c1, a2, b2, c2):
    a1, b1, c1 = Fraction(str(a1)), Fraction(str(b1)), Fraction(str(c1))
    a2, b2, c2 = Fraction(str(a2)), Fraction(str(b2)), Fraction(str(c2))
    det = a1*b2 - a2*b1
    if det == 0:
        if (a1*c2 - a2*c1) == 0 and (b1*c2 - b2*c1) == 0:
            raise ValueError("El sistema tiene infinitas soluciones (rectas coincidentes).")
        else:
            raise ValueError("El sistema no tiene solución (rectas paralelas).")

    x = (c1*b2 - c2*b1) / det
    y = (a1*c2 - a2*c1) / det

    exp_num_1 = fmt_expr_latex(c1, b1, "y")
    
    if a1 == 1:
        paso1_math = f"x = {exp_num_1}"
        sust_expr = f"{exp_num_1}"
    else:
        paso1_math = f"x = \\frac{{{exp_num_1}}}{{{format_frac_latex(a1)}}}"
        sust_expr = f"\\frac{{{exp_num_1}}}{{{format_frac_latex(a1)}}}"

    a2_str = "" if a2 == 1 else ("-" if a2 == -1 else format_frac_latex(a2))
    term_b2 = fmt_term_latex(b2, "y", force_sign=True)
    
    y_frac = format_frac_latex(y)
    x_frac = format_frac_latex(x)
    
    y_dec = format_dec(y)
    x_dec = format_dec(x)
    
    latex_pasos = (
        "Sistema de Ecuaciones Original:\n"
        f"$\\{{ {fmt_eq_latex(a1, b1, c1)}$\n"
        f"$\\{{ {fmt_eq_latex(a2, b2, c2)}$\n\n"
        "Método de Sustitución\n\n"
        "Idea: Despejar una incógnita en una ecuación y sustituirla en la otra.\n\n"
        f"Paso 1: Despejar x en la Ec. 1:\n"
        f"${paso1_math}$\n\n"
        f"Paso 2: Sustituir en la Ec. 2 y despejar y:\n"
        f"${a2_str}\\left({sust_expr}\\right) {term_b2} = {format_frac_latex(c2)}$\n"
        f"$\\Rightarrow y = {y_frac}$\n\n"
        f"Paso 3: Sustituir y en la expresión de x:\n"
        f"$x = {x_frac}$\n\n"
        "Solución Exacta (Fracción):\n"
        f"$(x, y) = \\left({x_frac}, {y_frac}\\right)$\n\n"
        "Solución Aproximada (Decimal):\n"
        f"$(x, y) \\approx ({x_dec}, {y_dec})$"
    )
    
    return format_frac(x), format_frac(y), [], latex_pasos


def resolver_2x2_igualacion(a1, b1, c1, a2, b2, c2):
    a1, b1, c1 = Fraction(str(a1)), Fraction(str(b1)), Fraction(str(c1))
    a2, b2, c2 = Fraction(str(a2)), Fraction(str(b2)), Fraction(str(c2))
    det = a1*b2 - a2*b1
    if det == 0:
        if (a1*c2 - a2*c1) == 0 and (b1*c2 - b2*c1) == 0:
            raise ValueError("El sistema tiene infinitas soluciones (rectas coincidentes).")
        else:
            raise ValueError("El sistema no tiene solución (rectas paralelas).")

    x = (c1*b2 - c2*b1) / det
    y = (a1*c2 - a2*c1) / det

    exp_num_1 = fmt_expr_latex(c1, b1, "y")
    exp_num_2 = fmt_expr_latex(c2, b2, "y")

    if a1 == 1:
        eq1_latex = f"x = {exp_num_1}"
        expr_1 = f"{exp_num_1}"
    else:
        eq1_latex = f"x = \\frac{{{exp_num_1}}}{{{format_frac_latex(a1)}}}"
        expr_1 = f"\\frac{{{exp_num_1}}}{{{format_frac_latex(a1)}}}"

    if a2 == 1:
        eq2_latex = f"x = {exp_num_2}"
        expr_2 = f"{exp_num_2}"
    else:
        eq2_latex = f"x = \\frac{{{exp_num_2}}}{{{format_frac_latex(a2)}}}"
        expr_2 = f"\\frac{{{exp_num_2}}}{{{format_frac_latex(a2)}}}"

    igual_latex = f"${expr_1} = {expr_2}$"
    
    y_frac = format_frac_latex(y)
    x_frac = format_frac_latex(x)
    
    y_dec = format_dec(y)
    x_dec = format_dec(x)

    latex_pasos = (
        "Sistema de Ecuaciones Original:\n"
        f"$\\{{ {fmt_eq_latex(a1, b1, c1)}$\n"
        f"$\\{{ {fmt_eq_latex(a2, b2, c2)}$\n\n"
        "Método de Igualación\n\n"
        "Idea: Despejar la misma incógnita en ambas ecuaciones e igualar las expresiones.\n\n"
        "Paso 1: Despejar x en ambas ecuaciones:\n"
        f"Ec. 1: ${eq1_latex}$\n"
        f"Ec. 2: ${eq2_latex}$\n\n"
        "Paso 2: Igualar miembro a miembro y despejar y:\n"
        f"{igual_latex}\n"
        f"$\\Rightarrow y = {y_frac}$\n\n"
        f"Paso 3: Sustituir y en cualquier expresión de x:\n"
        f"$x = {x_frac}$\n\n"
        "Solución Exacta (Fracción):\n"
        f"$(x, y) = \\left({x_frac}, {y_frac}\\right)$\n\n"
        "Solución Aproximada (Decimal):\n"
        f"$(x, y) \\approx ({x_dec}, {y_dec})$"
    )
    return format_frac(x), format_frac(y), [], latex_pasos



def resolver_2x2_eliminacion(a1, b1, c1, a2, b2, c2):
    a1, b1, c1 = Fraction(str(a1)), Fraction(str(b1)), Fraction(str(c1))
    a2, b2, c2 = Fraction(str(a2)), Fraction(str(b2)), Fraction(str(c2))
    det = a1*b2 - a2*b1
    if det == 0:
        if (a1*c2 - a2*c1) == 0 and (b1*c2 - b2*c1) == 0:
            raise ValueError("El sistema tiene infinitas soluciones (rectas coincidentes).")
        else:
            raise ValueError("El sistema no tiene solución (rectas paralelas).")

    x = (c1*b2 - c2*b1) / det
    y = (a1*c2 - a2*c1) / det

    var_elim = "y"
    if b1 == 0 or b2 == 0:
        var_elim = "x"
        
    y_frac = format_frac_latex(y)
    x_frac = format_frac_latex(x)
    y_dec = format_dec(y)
    x_dec = format_dec(x)

    eq1_orig = fmt_eq_latex(a1, b1, c1)
    eq2_orig = fmt_eq_latex(a2, b2, c2)
    
    latex_pasos = (
        "Sistema de Ecuaciones Original:\n"
        f"$\\{{ {eq1_orig}$\n"
        f"$\\{{ {eq2_orig}$\n\n"
        "Método de Eliminación (Reducción)\n\n"
        "Idea: sumar o restar las ecuaciones (o múltiplos de ellas) para eliminar una incógnita.\n\n"
    )
    
    if var_elim == "y":
        m1 = b2
        m2 = b1
        paso1_m1 = f"Ec. 1 por {format_frac_latex(m1)}" if m1 != 1 else "Ec. 1 por 1"
        paso1_m2 = f"Ec. 2 por {format_frac_latex(m2)}" if m2 != 1 else "Ec. 2 por 1"
        
        eq1_mod_left = f"{fmt_term_latex(a1*m1, 'x', False)} {fmt_term_latex(b1*m1, 'y', True)}".strip()
        eq2_mod_left = f"{fmt_term_latex(a2*m2, 'x', False)} {fmt_term_latex(b2*m2, 'y', True)}".strip()
        if not eq1_mod_left: eq1_mod_left = "0"
        if not eq2_mod_left: eq2_mod_left = "0"
        
        c1_m1_str = format_frac_latex(c1*m1)
        c2_m2_str = format_frac_latex(c2*m2)
        
        eq1_mod = f"{eq1_mod_left} = {c1_m1_str}"
        eq2_mod = f"{eq2_mod_left} = {c2_m2_str}"
        
        paso2_eq = f"$({eq1_mod_left}) - ({eq2_mod_left}) = {c1_m1_str} - {c2_m2_str}$"
        
        coef_keep = a1*m1 - a2*m2
        c_keep = c1*m1 - c2*m2
        term_keep = fmt_term_latex(coef_keep, 'x', False)
        if not term_keep: term_keep = "0"
        
        paso2_simp = f"${term_keep} = {format_frac_latex(c_keep)} \\Rightarrow x = {x_frac}$"
        
        term_a1_subst = f"{format_frac_latex(a1)}({x_frac})" if a1 != 1 else f"({x_frac})"
        if a1 == -1: term_a1_subst = f"-({x_frac})"
        if a1 == 0: term_a1_subst = ""
        term_b1_subst = fmt_term_latex(b1, 'y', force_sign=(a1!=0))
        
        c_minus_ax = c1 - a1*x
        term_b1_only = fmt_term_latex(b1, 'y', False)
        
        paso3_eq = f"${term_a1_subst} {term_b1_subst} = {format_frac_latex(c1)} \\Rightarrow {term_b1_only} = {format_frac_latex(c_minus_ax)} \\Rightarrow y = {y_frac}$"
        
        latex_pasos += (
            f"Paso 1: multiplicar la {paso1_m1} y la {paso1_m2}:\n"
            f"$\\{{ {eq1_mod}$\n"
            f"$\\{{ {eq2_mod}$\n\n"
            f"Paso 2: restar la Ec. 2 modificada de la Ec. 1:\n"
            f"{paso2_eq}\n"
            f"{paso2_simp}\n\n"
            f"Paso 3: sustituir x = {x_frac} en cualquier ecuación:\n"
            f"{paso3_eq}\n\n"
        )
    else:
        m1 = a2
        m2 = a1
        paso1_m1 = f"Ec. 1 por {format_frac_latex(m1)}" if m1 != 1 else "Ec. 1 por 1"
        paso1_m2 = f"Ec. 2 por {format_frac_latex(m2)}" if m2 != 1 else "Ec. 2 por 1"
        
        eq1_mod_left = f"{fmt_term_latex(a1*m1, 'x', False)} {fmt_term_latex(b1*m1, 'y', True)}".strip()
        eq2_mod_left = f"{fmt_term_latex(a2*m2, 'x', False)} {fmt_term_latex(b2*m2, 'y', True)}".strip()
        if not eq1_mod_left: eq1_mod_left = "0"
        if not eq2_mod_left: eq2_mod_left = "0"
        
        c1_m1_str = format_frac_latex(c1*m1)
        c2_m2_str = format_frac_latex(c2*m2)
        
        eq1_mod = f"{eq1_mod_left} = {c1_m1_str}"
        eq2_mod = f"{eq2_mod_left} = {c2_m2_str}"
        
        paso2_eq = f"$({eq1_mod_left}) - ({eq2_mod_left}) = {c1_m1_str} - {c2_m2_str}$"
        
        coef_keep = b1*m1 - b2*m2
        c_keep = c1*m1 - c2*m2
        term_keep = fmt_term_latex(coef_keep, 'y', False)
        if not term_keep: term_keep = "0"
        
        paso2_simp = f"${term_keep} = {format_frac_latex(c_keep)} \\Rightarrow y = {y_frac}$"
        
        term_b1_subst = f"{format_frac_latex(b1)}({y_frac})" if b1 != 1 else f"({y_frac})"
        if b1 == -1: term_b1_subst = f"-({y_frac})"
        if b1 == 0: term_b1_subst = ""
        term_a1_subst = fmt_term_latex(a1, 'x', False)
        
        c_minus_by = c1 - b1*y
        term_a1_only = fmt_term_latex(a1, 'x', False)
        
        paso3_eq = f"${term_a1_subst} + {term_b1_subst} = {format_frac_latex(c1)} \\Rightarrow {term_a1_only} = {format_frac_latex(c_minus_by)} \\Rightarrow x = {x_frac}$"
        
        latex_pasos += (
            f"Paso 1: multiplicar la {paso1_m1} y la {paso1_m2}:\n"
            f"$\\{{ {eq1_mod}$\n"
            f"$\\{{ {eq2_mod}$\n\n"
            f"Paso 2: restar la Ec. 2 modificada de la Ec. 1:\n"
            f"{paso2_eq}\n"
            f"{paso2_simp}\n\n"
            f"Paso 3: sustituir y = {y_frac} en cualquier ecuación:\n"
            f"{paso3_eq}\n\n"
        )

    latex_pasos += (
        "Solución Exacta (Fracción):\n"
        f"$(x, y) = \\left({x_frac}, {y_frac}\\right)$\n\n"
        "Solución Aproximada (Decimal):\n"
        f"$(x, y) \\approx ({x_dec}, {y_dec})$"
    )

    return format_frac(x), format_frac(y), [], latex_pasos


def resolver_2x2_cramer(a1, b1, c1, a2, b2, c2):
    a1, b1, c1 = Fraction(str(a1)), Fraction(str(b1)), Fraction(str(c1))
    a2, b2, c2 = Fraction(str(a2)), Fraction(str(b2)), Fraction(str(c2))
    
    det = a1*b2 - a2*b1
    if det == 0:
        if (a1*c2 - a2*c1) == 0 and (b1*c2 - b2*c1) == 0:
            raise ValueError("El sistema tiene infinitas soluciones (rectas coincidentes).")
        else:
            raise ValueError("El sistema no tiene solución (rectas paralelas).")

    x = (c1*b2 - c2*b1) / det
    y = (a1*c2 - a2*c1) / det

    x_frac = format_frac_latex(x)
    y_frac = format_frac_latex(y)

    d_val = det
    dx_val = c1*b2 - c2*b1
    dy_val = a1*c2 - a2*c1

    d_str = format_frac_latex(d_val)
    dx_str = format_frac_latex(dx_val)
    dy_str = format_frac_latex(dy_val)
    
    def fmt_det_2x2(name, e11, e12, e21, e22, res, p1, p2, p3, p4):
        l1 = f"${name} =$"
        l2 = f"$|\\quad {format_frac_latex(e11)} \\quad {format_frac_latex(e12)} \\quad|$"
        
        # Envolver en paréntesis si es negativo o fracción, de lo contrario solo ()
        def wrap(v):
            return f"({format_frac_latex(v)})"
            
        prod_str = f"{wrap(p1)}{wrap(p2)} - {wrap(p3)}{wrap(p4)}"
        l3 = f"$|\\quad {format_frac_latex(e21)} \\quad {format_frac_latex(e22)} \\quad| = {prod_str} = {format_frac_latex(res)}$"
        return f"{l1}\n{l2}\n{l3}\n"

    latex_pasos = (
        "Método 4 — Determinantes (Regla de Cramer 2x2)\n\n"
        "Idea: usar determinantes para calcular directamente cada incógnita.\n\n"
        "Para el sistema, se calcula:\n"
        "$D = (a)(d) - (b)(c), \\quad D_x = (e)(d) - (b)(f), \\quad D_y = (a)(f) - (e)(c)$\n"
        "$x = \\frac{D_x}{D}, \\quad y = \\frac{D_y}{D}$   (válido si $D \\neq 0$)\n\n"
        "Aplicando al sistema modelo:\n\n"
    )
    
    latex_pasos += fmt_det_2x2("D", a1, b1, a2, b2, d_val, a1, b2, b1, a2)
    latex_pasos += "\n"
    latex_pasos += fmt_det_2x2("D_x", c1, b1, c2, b2, dx_val, c1, b2, b1, c2)
    latex_pasos += "\n"
    latex_pasos += fmt_det_2x2("D_y", a1, c1, a2, c2, dy_val, a1, c2, c1, a2)
    latex_pasos += "\n"
    
    latex_pasos += (
        f"$x = \\frac{{D_x}}{{D}} = \\frac{{{dx_str}}}{{{d_str}}} = {x_frac}$\n\n"
        f"$y = \\frac{{D_y}}{{D}} = \\frac{{{dy_str}}}{{{d_str}}} = {y_frac}$\n\n"
        "Interpretación: $D \\neq 0 \\Rightarrow$ sistema con solución única.\n\n"
        f"Solución: $(x, y) = ({x_frac}, {y_frac})$"
    )

    return format_frac(x), format_frac(y), [], latex_pasos


def generar_procedimiento_2x2_imagen(latex_texto):
    import matplotlib.patches as patches
    import textwrap
    
    wrapped_lines = []
    for line in latex_texto.split('\n'):
        if line.startswith('Idea:') or line.startswith('Método') or line.startswith('Paso') or line.startswith('Aplicando') or line.startswith('Para el sistema') or line.startswith('Interpretación') or line.startswith('Solución') or line.startswith('Alternativa'):
            wrapped_lines.append(textwrap.fill(line, width=50))
        else:
            wrapped_lines.append(line)
    wrapped_text = '\n'.join(wrapped_lines)
    
    num_lines = len(wrapped_text.split('\n'))
    height = num_lines * 0.55
    
    fig = plt.figure(figsize=(5.5, max(4.0, height)))
    ax = fig.add_axes([0, 0, 1, 1])
    
    t = ax.text(0.04, 0.985, wrapped_text, fontsize=12, va='top', ha='left', 
                color='#1E293B', linespacing=1.8, zorder=2, transform=ax.transAxes)
                
    fig.canvas.draw()
    bbox = t.get_window_extent()
    text_height_inches = bbox.height / fig.dpi
    new_height = text_height_inches + 0.5
    
    fig.set_figheight(new_height)
    fig.canvas.draw()
    
    bbox_new = t.get_window_extent()
    bbox_axes = ax.transAxes.inverted().transform(bbox_new.get_points())
    y_min = bbox_axes[0][1]
    
    main_box = patches.FancyBboxPatch((0, y_min - 0.015), 1, 1 - (y_min - 0.015), 
                                      boxstyle="round,pad=0,rounding_size=0.015",
                                      ec="#C2410C", fc="#FFEDD5", lw=1.5, zorder=1,
                                      transform=ax.transAxes)
    ax.add_patch(main_box)
    
    ax.axis('off')
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0, 0, 0, 0))
    return fig


def generar_grafica_2x2(a1, b1, c1, a2, b2, c2, x_sol, y_sol):
    a1, b1, c1 = float(a1), float(b1), float(c1)
    a2, b2, c2 = float(a2), float(b2), float(c2)
    x_sol, y_sol = float(Fraction(str(x_sol))), float(Fraction(str(y_sol)))

    fig, ax = plt.subplots(figsize=(8, 4.5))
    
    margen = max(abs(x_sol) * 0.5, 5)
    x_vals = np.linspace(x_sol - margen, x_sol + margen, 200)
    
    y1_vals = (c1 - a1*x_vals) / b1 if b1 != 0 else np.full_like(x_vals, np.nan)
    y2_vals = (c2 - a2*x_vals) / b2 if b2 != 0 else np.full_like(x_vals, np.nan)
    
    if b1 != 0:
        ax.plot(x_vals, y1_vals, color='#EA580C', linewidth=2.5, label=f'Ec 1: {a1:g}x + {b1:g}y = {c1:g}', zorder=3)
    else:
        ax.axvline(c1/a1, color='#EA580C', linewidth=2.5, label=f'Ec 1: {a1:g}x = {c1:g}', zorder=3)
        
    if b2 != 0:
        ax.plot(x_vals, y2_vals, color='#3B82F6', linewidth=2.5, label=f'Ec 2: {a2:g}x + {b2:g}y = {c2:g}', zorder=3)
    else:
        ax.axvline(c2/a2, color='#3B82F6', linewidth=2.5, label=f'Ec 2: {a2:g}x = {c2:g}', zorder=3)
    
    ax.scatter([x_sol], [y_sol], color='#10B981', s=100, zorder=4, edgecolor='white', linewidth=1.5)
    ax.annotate(f'Solución: ({x_sol:.2g}, {y_sol:.2g})', (x_sol, y_sol), 
                textcoords="offset points", xytext=(0,15), ha='center', 
                color='#047857', fontweight='bold',
                bbox=dict(boxstyle="round,pad=0.3", fc="#D1FAE5", ec="#10B981", lw=1, alpha=0.9))
    
    ax.axhline(0, color='#94A3B8', linewidth=1.2, zorder=1)
    ax.axvline(0, color='#94A3B8', linewidth=1.2, zorder=1)
    ax.grid(True, linestyle='-', alpha=0.5, color='#F1F5F9', zorder=0)
    
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#CBD5E1')
    ax.spines['bottom'].set_color('#CBD5E1')
    
    ax.set_title("Intersección del Sistema 2x2", color='#1E293B', fontsize=14, fontweight='bold', pad=15)
    
    legend = ax.legend(loc='best', frameon=True, facecolor='#FFFFFF', edgecolor='#E2E8F0', labelcolor='#1E293B')
    legend.get_frame().set_alpha(0.85)
    
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0, 0, 0, 0))
    fig.tight_layout()
    return fig

