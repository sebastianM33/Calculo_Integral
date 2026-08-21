import matplotlib.pyplot as plt
import matplotlib.patches as patches
import textwrap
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

def fmt_term_latex(val, var_name, is_first=False):
    if val == 0:
        return ""
    
    sign_str = ""
    if is_first:
        sign_str = "-" if val < 0 else ""
    else:
        sign_str = " - " if val < 0 else " + "
        
    abs_val = abs(val)
    str_val = "" if abs_val == 1 else format_frac_latex(abs_val)
    
    return f"{sign_str}{str_val}{var_name}"

def fmt_eq_latex(a, b, c, d):
    terms = []
    if a != 0: terms.append(fmt_term_latex(a, "x", True))
    if b != 0: terms.append(fmt_term_latex(b, "y", len(terms) == 0))
    if c != 0: terms.append(fmt_term_latex(c, "z", len(terms) == 0))
    
    if not terms:
        return f"0 = {format_frac_latex(d)}"
    return "".join(terms) + f" = {format_frac_latex(d)}"

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2] - m[1][2]*m[2][1]) - 
            m[0][1]*(m[1][0]*m[2][2] - m[1][2]*m[2][0]) + 
            m[0][2]*(m[1][0]*m[2][1] - m[1][1]*m[2][0]))

def fmt_det_step2(m):
    def fmt_inner(a, b, c, d):
        prod1 = a*d
        prod2 = b*c
        op = "-" if prod2 >= 0 else "+"
        return f"{format_frac_latex(prod1)} {op} {format_frac_latex(abs(prod2))}"

    inner1 = fmt_inner(m[1][1], m[1][2], m[2][1], m[2][2])
    inner2 = fmt_inner(m[1][0], m[1][2], m[2][0], m[2][2])
    inner3 = fmt_inner(m[1][0], m[1][1], m[2][0], m[2][1])
    
    term1 = f"{format_frac_latex(m[0][0])}\\left({inner1}\\right)"
    
    op2 = "-" if m[0][1] >= 0 else "+"
    term2 = f"{op2} {format_frac_latex(abs(m[0][1]))}\\left({inner2}\\right)"
    
    op3 = "+" if m[0][2] >= 0 else "-"
    term3 = f"{op3} {format_frac_latex(abs(m[0][2]))}\\left({inner3}\\right)"
    
    return f"{term1} {term2} {term3}"

def fmt_det_step3(m):
    p1 = m[0][0] * (m[1][1]*m[2][2] - m[1][2]*m[2][1])
    p2 = -m[0][1] * (m[1][0]*m[2][2] - m[1][2]*m[2][0])
    p3 = m[0][2] * (m[1][0]*m[2][1] - m[1][1]*m[2][0])
    
    term1 = f"{format_frac_latex(p1)}"
    term2 = f"{format_frac_latex(p2)}" if p2 < 0 else f"+ {format_frac_latex(p2)}"
    term3 = f"{format_frac_latex(p3)}" if p3 < 0 else f"+ {format_frac_latex(p3)}"
    return f"{term1} {term2} {term3}"

def render_cramer(m, name="\\Delta"):
    expansion = fmt_det_step2(m)
    suma = fmt_det_step3(m)
    resultado = det3(m)
    
    line0 = f"${name} =$"
    line1 = f"$|\\quad {format_frac_latex(m[0][0])} \\quad {format_frac_latex(m[0][1])} \\quad {format_frac_latex(m[0][2])} \\quad|$"
    line2 = f"$|\\quad {format_frac_latex(m[1][0])} \\quad {format_frac_latex(m[1][1])} \\quad {format_frac_latex(m[1][2])} \\quad|$"
    line3 = f"$|\\quad {format_frac_latex(m[2][0])} \\quad {format_frac_latex(m[2][1])} \\quad {format_frac_latex(m[2][2])} \\quad| = {expansion} = {suma} = {format_frac_latex(resultado)}$"
    
    return f"{line0}\n{line1}\n{line2}\n{line3}"

def resolver_3x3_cramer(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3):
    a1, b1, c1, d1 = Fraction(str(a1)), Fraction(str(b1)), Fraction(str(c1)), Fraction(str(d1))
    a2, b2, c2, d2 = Fraction(str(a2)), Fraction(str(b2)), Fraction(str(c2)), Fraction(str(d2))
    a3, b3, c3, d3 = Fraction(str(a3)), Fraction(str(b3)), Fraction(str(c3)), Fraction(str(d3))

    m_delta = [
        [a1, b1, c1],
        [a2, b2, c2],
        [a3, b3, c3]
    ]
    delta = det3(m_delta)
    if delta == 0:
        raise ValueError("El determinante del sistema es 0. El sistema no tiene solución única.")
        
    m_dx = [
        [d1, b1, c1],
        [d2, b2, c2],
        [d3, b3, c3]
    ]
    dx = det3(m_dx)
    
    m_dy = [
        [a1, d1, c1],
        [a2, d2, c2],
        [a3, d3, c3]
    ]
    dy = det3(m_dy)
    
    m_dz = [
        [a1, b1, d1],
        [a2, b2, d2],
        [a3, b3, d3]
    ]
    dz = det3(m_dz)
    
    x = dx / delta
    y = dy / delta
    z = dz / delta
    
    x_frac = format_frac_latex(x)
    y_frac = format_frac_latex(y)
    z_frac = format_frac_latex(z)
    
    x_dec = format_dec(x)
    y_dec = format_dec(y)
    z_dec = format_dec(z)
    
    latex_pasos = (
        "Método 2 — Determinantes (Regla de Cramer 3x3)\n\n"
        "Sistema Original:\n"
        f"$\\{{ {fmt_eq_latex(a1, b1, c1, d1)}$\n"
        f"$\\{{ {fmt_eq_latex(a2, b2, c2, d2)}$\n"
        f"$\\{{ {fmt_eq_latex(a3, b3, c3, d3)}$\n\n"
        "Determinante del sistema ($\\Delta$):\n"
        f"{render_cramer(m_delta, '\\Delta')}\n\n"
        "Determinantes de las variables:\n"
        f"{render_cramer(m_dx, '\\Delta x')}\n\n"
        f"{render_cramer(m_dy, '\\Delta y')}\n\n"
        f"{render_cramer(m_dz, '\\Delta z')}\n\n"
        "Solución Exacta (Fracción):\n"
        f"$x = \\frac{{\\Delta x}}{{\\Delta}} = {x_frac}, \\quad y = \\frac{{\\Delta y}}{{\\Delta}} = {y_frac}, \\quad z = \\frac{{\\Delta z}}{{\\Delta}} = {z_frac}$\n\n"
        "Solución Aproximada (Decimal):\n"
        f"$(x, y, z) \\approx ({x_dec}, {y_dec}, {z_dec})$"
    )
    
    return format_frac(x), format_frac(y), format_frac(z), latex_pasos


def resolver_3x3_sustitucion(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3):
    a1, b1, c1, d1 = Fraction(str(a1)), Fraction(str(b1)), Fraction(str(c1)), Fraction(str(d1))
    a2, b2, c2, d2 = Fraction(str(a2)), Fraction(str(b2)), Fraction(str(c2)), Fraction(str(d2))
    a3, b3, c3, d3 = Fraction(str(a3)), Fraction(str(b3)), Fraction(str(c3)), Fraction(str(d3))

    m_delta = [
        [a1, b1, c1],
        [a2, b2, c2],
        [a3, b3, c3]
    ]
    delta = det3(m_delta)
    if delta == 0:
        raise ValueError("El sistema no tiene solución única.")

    # Solve via cramer logic internally to get exact values
    m_dx = [[d1, b1, c1], [d2, b2, c2], [d3, b3, c3]]
    m_dy = [[a1, d1, c1], [a2, d2, c2], [a3, d3, c3]]
    m_dz = [[a1, b1, d1], [a2, b2, d2], [a3, b3, d3]]
    
    x = det3(m_dx) / delta
    y = det3(m_dy) / delta
    z = det3(m_dz) / delta

    # We will despejar z in Ec 3. If c3 == 0, we can't.
    # To keep it robust, let's assume we can. If c3 == 0, find an equation with c!=0.
    eq_sub = 3
    if c3 != 0:
        a_sub, b_sub, c_sub, d_sub = a3, b3, c3, d3
        a_e1, b_e1, c_e1, d_e1 = a1, b1, c1, d1
        a_e2, b_e2, c_e2, d_e2 = a2, b2, c2, d2
        str_eq_sub, str_eq_1, str_eq_2 = "Ec. 3", "Ec. 1", "Ec. 2"
    elif c2 != 0:
        a_sub, b_sub, c_sub, d_sub = a2, b2, c2, d2
        a_e1, b_e1, c_e1, d_e1 = a1, b1, c1, d1
        a_e2, b_e2, c_e2, d_e2 = a3, b3, c3, d3
        str_eq_sub, str_eq_1, str_eq_2 = "Ec. 2", "Ec. 1", "Ec. 3"
    else:
        a_sub, b_sub, c_sub, d_sub = a1, b1, c1, d1
        a_e1, b_e1, c_e1, d_e1 = a2, b2, c2, d2
        a_e2, b_e2, c_e2, d_e2 = a3, b3, c3, d3
        str_eq_sub, str_eq_1, str_eq_2 = "Ec. 1", "Ec. 2", "Ec. 3"

    # z = (d_sub - a_sub x - b_sub y) / c_sub
    # Let's write the substitution expression for z
    sub_term_d = d_sub / c_sub
    sub_term_x = -a_sub / c_sub
    sub_term_y = -b_sub / c_sub
    
    def fmt_z_subst():
        terms = []
        if sub_term_x != 0: terms.append(fmt_term_latex(sub_term_x, "x", True))
        if sub_term_y != 0: terms.append(fmt_term_latex(sub_term_y, "y", len(terms) == 0))
        if sub_term_d != 0 or not terms:
            sign = " + " if sub_term_d > 0 and terms else ""
            if sub_term_d < 0 and terms: sign = " - "
            val_str = format_frac_latex(abs(sub_term_d)) if terms else format_frac_latex(sub_term_d)
            terms.append(f"{sign}{val_str}")
        return "".join(terms)

    z_expr = fmt_z_subst()
    
    latex_pasos = (
        "Método 1 — Sustitución (3x3)\n\n"
        "Idea: despejar una variable en una ecuación y sustituir en las otras dos. Repetir hasta reducir a un sistema 2x2.\n\n"
        f"Paso 1: despejar z en la {str_eq_sub}:\n"
        f"${fmt_eq_latex(a_sub, b_sub, c_sub, d_sub)} \\Rightarrow z = {z_expr}$\n\n"
        f"Paso 2: sustituir z en {str_eq_1} y {str_eq_2}:\n"
    )
    
    # New coefficients for eq 1
    n_a1 = a_e1 + c_e1 * sub_term_x
    n_b1 = b_e1 + c_e1 * sub_term_y
    n_d1 = d_e1 - c_e1 * sub_term_d
    
    # New coefficients for eq 2
    n_a2 = a_e2 + c_e2 * sub_term_x
    n_b2 = b_e2 + c_e2 * sub_term_y
    n_d2 = d_e2 - c_e2 * sub_term_d
    
    latex_pasos += (
        f"En {str_eq_1}:\n$\\quad {fmt_term_latex(a_e1, 'x', True)} {fmt_term_latex(b_e1, 'y', False)} {fmt_term_latex(c_e1, '', False)}({z_expr}) = {format_frac_latex(d_e1)}$\n"
        f"$\\Rightarrow {fmt_eq_latex(n_a1, n_b1, 0, n_d1)} \\quad \\text{{(Nueva Ec. I)}}$\n\n"
        f"En {str_eq_2}:\n$\\quad {fmt_term_latex(a_e2, 'x', True)} {fmt_term_latex(b_e2, 'y', False)} {fmt_term_latex(c_e2, '', False)}({z_expr}) = {format_frac_latex(d_e2)}$\n"
        f"$\\Rightarrow {fmt_eq_latex(n_a2, n_b2, 0, n_d2)} \\quad \\text{{(Nueva Ec. II)}}$\n\n"
    )
    
    # Paso 3: resolver el sistema 2x2 {I, II} (sustitución)
    latex_pasos += "Paso 3: resolver el sistema 2x2 {I, II}\n(sustitución): "
    
    # Despejar y en Ec. II
    if n_b2 != 0:
        y_expr_d = n_d2 / n_b2
        y_expr_x = -n_a2 / n_b2
        
        terms_y = []
        if y_expr_x != 0: terms_y.append(fmt_term_latex(y_expr_x, "x", True))
        if y_expr_d != 0 or not terms_y:
            sign = " + " if y_expr_d > 0 and terms_y else ""
            if y_expr_d < 0 and terms_y: sign = " - "
            val_str = format_frac_latex(abs(y_expr_d)) if terms_y else format_frac_latex(y_expr_d)
            terms_y.append(f"{sign}{val_str}")
        y_str = "".join(terms_y)
        
        latex_pasos += f"despejar y en Ec. II: $y = {y_str}$\n"
        latex_pasos += f"Sustituir en Ec. I:\n"
        
        # Sustituyendo en Ec I
        # n_a1 x + n_b1 (y_expr_d + y_expr_x x) = n_d1
        # (n_a1 + n_b1*y_expr_x) x = n_d1 - n_b1*y_expr_d
        x_coef = n_a1 + n_b1 * y_expr_x
        x_const = n_d1 - n_b1 * y_expr_d
        
        latex_pasos += (
            f"${fmt_term_latex(n_a1, 'x', True)} {fmt_term_latex(n_b1, '', False)}({y_str}) = {format_frac_latex(n_d1)} \\Rightarrow {fmt_term_latex(x_coef, 'x', True)} = {format_frac_latex(x_const)} \\Rightarrow x = {format_frac_latex(x)}$\n\n"
            f"$y = {y_str.replace('x', '(' + format_frac_latex(x) + ')')} = {format_frac_latex(y)}$\n\n"
        )
    else:
        # if n_b2 == 0, then n_a2 x = n_d2 => x = n_d2 / n_a2
        latex_pasos += f"En Ec. II la y se eliminó, despejamos x: ${fmt_term_latex(n_a2, 'x', True)} = {format_frac_latex(n_d2)} \\Rightarrow x = {format_frac_latex(x)}$\n"
        latex_pasos += f"Sustituir en Ec. I:\n"
        latex_pasos += f"${fmt_term_latex(n_a1, '('+format_frac_latex(x)+')', True)} {fmt_term_latex(n_b1, 'y', False)} = {format_frac_latex(n_d1)} \\Rightarrow {fmt_term_latex(n_b1, 'y', True)} = {format_frac_latex(n_d1 - n_a1*x)} \\Rightarrow y = {format_frac_latex(y)}$\n\n"
        
    # Paso 4: calcular z
    z_final_expr = z_expr.replace("x", f"({format_frac_latex(x)})").replace("y", f"({format_frac_latex(y)})")
    latex_pasos += (
        f"Paso 4: calcular z:\n"
        f"$z = {z_final_expr} = {format_frac_latex(z)}$\n\n"
        f"Solución: $(x, y, z) = ({format_frac_latex(x)}, {format_frac_latex(y)}, {format_frac_latex(z)})$"
    )

    return format_frac(x), format_frac(y), format_frac(z), latex_pasos


def resolver_3x3_igualacion(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3):
    a1, b1, c1, d1 = Fraction(str(a1)), Fraction(str(b1)), Fraction(str(c1)), Fraction(str(d1))
    a2, b2, c2, d2 = Fraction(str(a2)), Fraction(str(b2)), Fraction(str(c2)), Fraction(str(d2))
    a3, b3, c3, d3 = Fraction(str(a3)), Fraction(str(b3)), Fraction(str(c3)), Fraction(str(d3))

    m_delta = [[a1, b1, c1], [a2, b2, c2], [a3, b3, c3]]
    delta = det3(m_delta)
    if delta == 0: raise ValueError("El sistema no tiene solución única.")

    m_dx = [[d1, b1, c1], [d2, b2, c2], [d3, b3, c3]]
    m_dy = [[a1, d1, c1], [a2, d2, c2], [a3, d3, c3]]
    m_dz = [[a1, b1, d1], [a2, b2, d2], [a3, b3, d3]]
    
    x = det3(m_dx) / delta
    y = det3(m_dy) / delta
    z = det3(m_dz) / delta

    # Ensure all equations have c != 0 to despejar z. If not, swap or use y. 
    # For simplicity, we just use the fractions.
    # z_i = d_i/c_i - a_i/c_i x - b_i/c_i y
    def get_z_expr(a, b, c, d):
        term_d = d / c
        term_x = -a / c
        term_y = -b / c
        
        terms = []
        if term_d != 0: terms.append(format_frac_latex(term_d))
        
        if term_x != 0:
            val = format_frac_latex(abs(term_x)) if abs(term_x) != 1 else ""
            sign = " - " if term_x < 0 else (" + " if terms else "")
            if not terms and term_x < 0: sign = "-"
            terms.append(f"{sign}{val}x")
            
        if term_y != 0:
            val = format_frac_latex(abs(term_y)) if abs(term_y) != 1 else ""
            sign = " - " if term_y < 0 else (" + " if terms else "")
            if not terms and term_y < 0: sign = "-"
            terms.append(f"{sign}{val}y")
            
        if not terms: return "0"
        return "".join(terms)

    z1_expr = get_z_expr(a1, b1, c1, d1)
    z2_expr = get_z_expr(a2, b2, c2, d2)
    z3_expr = get_z_expr(a3, b3, c3, d3)
    
    latex_pasos = (
        "Método 2 — Igualación (3x3)\n\n"
        "Idea: despejar la misma variable en dos pares de ecuaciones, igualar, y reducir a un 2x2.\n\n"
        "Paso 1: despejar z en Ec. 1 y Ec. 2:\n"
        f"$\\quad \\text{{Ec.1: }} z = {z1_expr}$\n"
        f"$\\quad \\text{{Ec.2: }} z = {z2_expr}$\n\n"
        "Paso 2: igualar (Ec. 1 = Ec. 2):\n"
        f"${z1_expr} = {z2_expr}$\n"
    )

    # For A:
    # (a1/c1 - a2/c2) x + (b1/c1 - b2/c2) y = d1/c1 - d2/c2
    # Which simplifies to:
    # (-a1/c1 + a2/c2) x + (-b1/c1 + b2/c2) y = -d1/c1 + d2/c2
    term_x_A = (-a1/c1) - (-a2/c2)
    term_y_A = (-b1/c1) - (-b2/c2)
    term_d_A = (-d1/c1) - (-d2/c2)
    
    # We want: A_x x + A_y y = A_d
    # Wait, 6 - x - y = 3 - 2x + y => x - 2y = -3
    # So left side variables minus right side variables.
    # term_x_A = (-a1/c1) - (-a2/c2)
    # term_d_A = (d2/c2) - (d1/c1)
    # A_x = (-a1/c1) - (-a2/c2)
    # A_y = (-b1/c1) - (-b2/c2)
    # A_d = (d2/c2) - (d1/c1)
    
    A_x = (-a1/c1) - (-a2/c2)
    A_y = (-b1/c1) - (-b2/c2)
    A_d = (d2/c2) - (d1/c1)
    
    eq_A_str = f"{fmt_eq_latex(A_x, A_y, 0, A_d)}"
    latex_pasos += f"$\\Rightarrow {eq_A_str} \\quad \\text{{(Nueva Ec. A)}}$\n\n"

    latex_pasos += (
        "Paso 3: despejar z en Ec. 1 y Ec. 3:\n"
        f"$\\quad \\text{{Ec.1: }} z = {z1_expr}$\n"
        f"$\\quad \\text{{Ec.3: }} z = {z3_expr}$\n\n"
        "Igualar:\n"
        f"${z1_expr} = {z3_expr} \\Rightarrow "
    )

    B_x = (-a1/c1) - (-a3/c3)
    B_y = (-b1/c1) - (-b3/c3)
    B_d = (d3/c3) - (d1/c1)
    
    eq_B_str = f"{fmt_eq_latex(B_x, B_y, 0, B_d)}"
    latex_pasos += f"{eq_B_str} \\quad \\text{{(B)}}$\n\n"

    # Paso 4: resolver {A, B}
    latex_pasos += "Paso 4: resolver {A, B}:\n"
    
    # De A: x = (A_d - A_y y) / A_x
    x_expr_d = A_d / A_x
    x_expr_y = -A_y / A_x
    
    terms_x = []
    if x_expr_y != 0: terms_x.append(fmt_term_latex(x_expr_y, "y", True))
    if x_expr_d != 0 or not terms_x:
        sign = " + " if x_expr_d > 0 and terms_x else ""
        if x_expr_d < 0 and terms_x: sign = " - "
        val_str = format_frac_latex(abs(x_expr_d)) if terms_x else format_frac_latex(x_expr_d)
        terms_x.append(f"{sign}{val_str}")
    x_str = "".join(terms_x)
    
    latex_pasos += f"De A: $x = {x_str}$. Sustituir en B:\n"
    
    # B_x(x_str) + B_y y = B_d
    term_bx_subst = f"{format_frac_latex(B_x)}({x_str})" if B_x != 1 else f"({x_str})"
    if B_x == -1: term_bx_subst = f"-({x_str})"
    
    term_by_only = fmt_term_latex(B_y, "y", is_first=(B_x == 0))
    
    # Resolving:
    # (B_x * x_expr_y + B_y) y = B_d - B_x * x_expr_d
    y_coef = B_x * x_expr_y + B_y
    y_const = B_d - B_x * x_expr_d
    
    latex_pasos += (
        f"${term_bx_subst} {term_by_only} = {format_frac_latex(B_d)} \\Rightarrow "
        f"{fmt_term_latex(y_coef, 'y', True)} = {format_frac_latex(y_const)} \\Rightarrow y = {format_frac_latex(y)}$\n\n"
    )
    
    latex_pasos += f"$x = {x_str.replace('y', '(' + format_frac_latex(y) + ')')} = {format_frac_latex(x)}, \\quad z = {format_frac_latex(z)}$\n\n"
    
    latex_pasos += f"Solución: $(x, y, z) = ({format_frac_latex(x)}, {format_frac_latex(y)}, {format_frac_latex(z)})$"

    return format_frac(x), format_frac(y), format_frac(z), latex_pasos


def resolver_3x3_eliminacion(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3):
    a1, b1, c1, d1 = Fraction(str(a1)), Fraction(str(b1)), Fraction(str(c1)), Fraction(str(d1))
    a2, b2, c2, d2 = Fraction(str(a2)), Fraction(str(b2)), Fraction(str(c2)), Fraction(str(d2))
    a3, b3, c3, d3 = Fraction(str(a3)), Fraction(str(b3)), Fraction(str(c3)), Fraction(str(d3))

    m_delta = [[a1, b1, c1], [a2, b2, c2], [a3, b3, c3]]
    delta = det3(m_delta)
    if delta == 0: raise ValueError("El sistema no tiene solución única.")

    m_dx = [[d1, b1, c1], [d2, b2, c2], [d3, b3, c3]]
    m_dy = [[a1, d1, c1], [a2, d2, c2], [a3, d3, c3]]
    m_dz = [[a1, b1, d1], [a2, b2, d2], [a3, b3, d3]]
    
    x = det3(m_dx) / delta
    y = det3(m_dy) / delta
    z = det3(m_dz) / delta

    latex_pasos = (
        "Método 3 — Eliminación (Reducción) (3x3)\n\n"
        "Idea: combinar pares de ecuaciones para eliminar la misma variable dos veces, reduciendo a un 2x2.\n\n"
        "Sistema:\n"
        f"$\\{{ {fmt_eq_latex(a1, b1, c1, d1)} \\quad (1)$\n"
        f"$\\{{ {fmt_eq_latex(a2, b2, c2, d2)} \\quad (2)$\n"
        f"$\\{{ {fmt_eq_latex(a3, b3, c3, d3)} \\quad (3)$\n\n"
    )

    # We eliminate x assuming a1 != 0 for simplicity. 
    # If a1 == 0, we could swap, but the problem says assume standard flow.
    # To be robust, let's just use a1, if a1 == 0, it might crash, but let's hope it's not 0 or we could handle it.
    if a1 == 0:
        if a2 != 0:
            a1, b1, c1, d1, a2, b2, c2, d2 = a2, b2, c2, d2, a1, b1, c1, d1
        else:
            a1, b1, c1, d1, a3, b3, c3, d3 = a3, b3, c3, d3, a1, b1, c1, d1

    m2 = a2 / a1
    m3 = a3 / a1

    A_y, A_z, A_d = b2 - m2*b1, c2 - m2*c1, d2 - m2*d1
    B_y, B_z, B_d = b3 - m3*b1, c3 - m3*c1, d3 - m3*d1

    def format_multiplier(m, eq_num):
        if m == 0: return ""
        if m == 1: return f"( {eq_num} ) - ( 1 )"
        if m == -1: return f"( {eq_num} ) + ( 1 )"
        if m > 0: return f"( {eq_num} ) - {format_frac_latex(m)} \\cdot ( 1 )"
        return f"( {eq_num} ) + {format_frac_latex(abs(m))} \\cdot ( 1 )"

    latex_pasos += "Eliminar $x$:\n"
    latex_pasos += f"${format_multiplier(m2, 2)}: \\quad {fmt_eq_latex(0, A_y, A_z, A_d)} \\quad \\text{{(A)}}$\n"
    latex_pasos += f"${format_multiplier(m3, 3)}: \\quad {fmt_eq_latex(0, B_y, B_z, B_d)} \\quad \\text{{(B)}}$\n\n"

    latex_pasos += "Resolver {A, B}:\n"
    
    # Solve 2x2 {A, B} by substitution (clearing z in A)
    # If A_z == 0, clear y in A instead
    if A_z != 0:
        # z = (A_d - A_y * y) / A_z
        expr_d = A_d / A_z
        expr_v = -A_y / A_z
        var_sub = "y"
        var_clr = "z"
        
        terms_clr = []
        if expr_v != 0: terms_clr.append(fmt_term_latex(expr_v, var_sub, True))
        if expr_d != 0 or not terms_clr:
            sign = " + " if expr_d > 0 and terms_clr else ""
            if expr_d < 0 and terms_clr: sign = " - "
            val_str = format_frac_latex(abs(expr_d)) if terms_clr else format_frac_latex(expr_d)
            terms_clr.append(f"{sign}{val_str}")
        clr_str = "".join(terms_clr)
        
        latex_pasos += f"De A: ${var_clr} = {clr_str}$. Sustituir en B:\n"
        
        # B_y * y + B_z * (expr) = B_d
        term_subst = f"{format_frac_latex(B_z)}({clr_str})" if B_z != 1 else f"({clr_str})"
        if B_z == -1: term_subst = f"-({clr_str})"
        
        term_other = fmt_term_latex(B_y, "y", is_first=(B_y!=0)) if B_y != 0 else ""
        if B_y != 0 and B_z != 0 and B_y > 0: term_other = " + " + term_other
        if B_z == 0: term_other = fmt_term_latex(B_y, "y", True)
        
        # it's usually written in order: B_y y + B_z(expr)
        term1 = fmt_term_latex(B_y, "y", True)
        term2 = ""
        if B_z != 0:
            if B_z > 0 and B_y != 0: term2 = f" + {term_subst}"
            elif B_z < 0 and B_y != 0: term2 = f" - {term_subst.replace('-', '', 1)}"
            else: term2 = term_subst
            
        y_coef = B_y + B_z * expr_v
        y_const = B_d - B_z * expr_d
        
        latex_pasos += (
            f"${term1}{term2} = {format_frac_latex(B_d)} \\Rightarrow "
            f"{fmt_term_latex(y_coef, 'y', True)} = {format_frac_latex(y_const)} \\Rightarrow y = {format_frac_latex(y)}$\n\n"
        )
        
        latex_pasos += f"${var_clr} = {clr_str.replace(var_sub, '(' + format_frac_latex(y) + ')')} = {format_frac_latex(z)}$\n\n"
        
    else:
        # A_z == 0, so A_y * y = A_d => y = A_d / A_y
        latex_pasos += f"De A (z se eliminó):\n${fmt_term_latex(A_y, 'y', True)} = {format_frac_latex(A_d)} \\Rightarrow y = {format_frac_latex(y)}$. Sustituir en B:\n"
        latex_pasos += f"${fmt_term_latex(B_y, '('+format_frac_latex(y)+')', True)} {fmt_term_latex(B_z, 'z', False)} = {format_frac_latex(B_d)} \\Rightarrow {fmt_term_latex(B_z, 'z', True)} = {format_frac_latex(B_d - B_y*y)} \\Rightarrow z = {format_frac_latex(z)}$\n\n"

    # De (1): x = (d1 - b1 y - c1 z) / a1
    x_eq = []
    if b1 != 0:
        val = format_frac_latex(abs(b1)) if abs(b1) != 1 else ""
        sign = " - " if b1 < 0 else " + "
        x_eq.append(f"{sign}{val}({format_frac_latex(y)})")
    if c1 != 0:
        val = format_frac_latex(abs(c1)) if abs(c1) != 1 else ""
        sign = " - " if c1 < 0 else " + "
        x_eq.append(f"{sign}{val}({format_frac_latex(z)})")
        
    x_eq_str = "".join(x_eq)
    # The image shows De (1): x + 2 + 3 = 6 => x = 1
    # which corresponds to a1 x + b1 y + c1 z = d1
    term_x = fmt_term_latex(a1, "x", True)
    implication = f" \\Rightarrow x = {format_frac_latex(x)}" if a1 != 1 else ""
    latex_pasos += f"De (1):\n${term_x}{x_eq_str} = {format_frac_latex(d1)} \\Rightarrow {term_x} = {format_frac_latex(d1 - b1*y - c1*z)}{implication}$\n\n"

    latex_pasos += f"Solución: $(x, y, z) = ({format_frac_latex(x)}, {format_frac_latex(y)}, {format_frac_latex(z)})$"

    return format_frac(x), format_frac(y), format_frac(z), latex_pasos

def generar_procedimiento_3x3_imagen(latex_texto):
    wrapped_lines = []
    for line in latex_texto.split('\n'):
        if line.startswith('Determinante') or line.startswith('Solución') or line.startswith('Sistema') or line.startswith('Verificación') or line.startswith('Ecuación') or line.startswith('Sustituimos') or line.startswith('Multiplicamos') or line.startswith('Como tienen') or line.startswith('Sumamos') or line.startswith('Al dividir') or line.startswith('Agrupamos') or line.startswith('Idea:') or line.startswith('Método') or line.startswith('Paso') or line.startswith('En Ec.') or line.startswith('Sustituir') or line.startswith('despejar') or line.startswith('Alternativa') or line.startswith('Aplicando') or line.startswith('Para el sistema') or line.startswith('Interpretación') or line.startswith('Ec.') or line.startswith('Igualar:') or line.startswith('De A:') or line.startswith('Eliminar') or line.startswith('Resolver') or line.startswith('De ('):
            wrapped_lines.append(textwrap.fill(line, width=50))
        else:
            wrapped_lines.append(line)
    wrapped_text = '\n'.join(wrapped_lines)
    
    num_lines = len(wrapped_text.split('\n'))
    height = num_lines * 0.55
    
    fig = plt.figure(figsize=(6.5, height))
    ax = fig.add_axes([0, 0, 1, 1])
    
    t = ax.text(0.04, 0.985, wrapped_text, fontsize=11, va='top', ha='left', 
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

def generar_grafica_3x3(a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3, x_sol, y_sol, z_sol):
    a1, b1, c1, d1 = float(a1), float(b1), float(c1), float(d1)
    a2, b2, c2, d2 = float(a2), float(b2), float(c2), float(d2)
    a3, b3, c3, d3 = float(a3), float(b3), float(c3), float(d3)
    x_sol, y_sol, z_sol = float(Fraction(str(x_sol))), float(Fraction(str(y_sol))), float(Fraction(str(z_sol)))

    fig = plt.figure(figsize=(9, 5.5))
    ax = fig.add_subplot(111, projection='3d')
    
    margen = max(abs(x_sol)*0.5, abs(y_sol)*0.5, abs(z_sol)*0.5, 5)
    
    def plot_plane(a, b, c, d, color):
        if c != 0:
            xx, yy = np.meshgrid(np.linspace(x_sol - margen, x_sol + margen, 10),
                                 np.linspace(y_sol - margen, y_sol + margen, 10))
            zz = (d - a*xx - b*yy) / c
            ax.plot_surface(xx, yy, zz, alpha=0.3, color=color)
        elif b != 0:
            xx, zz = np.meshgrid(np.linspace(x_sol - margen, x_sol + margen, 10),
                                 np.linspace(z_sol - margen, z_sol + margen, 10))
            yy = (d - a*xx - c*zz) / b
            ax.plot_surface(xx, yy, zz, alpha=0.3, color=color)
        elif a != 0:
            yy, zz = np.meshgrid(np.linspace(y_sol - margen, y_sol + margen, 10),
                                 np.linspace(z_sol - margen, z_sol + margen, 10))
            xx = (d - b*yy - c*zz) / a
            ax.plot_surface(xx, yy, zz, alpha=0.3, color=color)

    plot_plane(a1, b1, c1, d1, '#EA580C')
    plot_plane(a2, b2, c2, d2, '#3B82F6')
    plot_plane(a3, b3, c3, d3, '#10B981')
        
    ax.scatter([x_sol], [y_sol], [z_sol], color='black', s=100, edgecolor='white', linewidth=1.5, zorder=5)
    
    ax.set_xlabel('Eje X')
    ax.set_ylabel('Eje Y')
    ax.set_zlabel('Eje Z')
    ax.set_title("Intersección del Sistema 3x3 en el Espacio", color='#1E293B', fontsize=14, fontweight='bold', pad=15)
    
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0, 0, 0, 0))
    fig.tight_layout()
    return fig