import matplotlib.pyplot as plt
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
from typing import Any

def interpretar_expresion(expr_str: str) -> Any:
    try:
        expr_str_clean = expr_str.lower().strip()
        import re
        expr_str_clean = re.sub(r'\s*d[a-z]$', '', expr_str_clean)
        
        # Heurística: si hay un solo '/' y es una fracción parcial, envolver numerador y denominador
        if expr_str_clean.count('/') == 1:
            num, den = expr_str_clean.split('/')
            expr_str_clean = f"({num.strip()}) / ({den.strip()})"
        
        expr_str_clean = expr_str_clean.replace('np.', '').replace('math.', '')
        expr_str_clean = expr_str_clean.replace('^', '**')
        
        transformations = (standard_transformations + (implicit_multiplication_application,))
        expr = parse_expr(expr_str_clean, transformations=transformations)
        
        if sp.Symbol('e') in expr.free_symbols:
            expr = expr.subs(sp.Symbol('e'), sp.E)
            
        simbolos = list(expr.free_symbols)
        if len(simbolos) > 1:
            raise ValueError("La expresión solo puede tener una variable.")
        var_sym = simbolos[0] if simbolos else sp.Symbol('x')
        
        return expr, var_sym
    except Exception as e:
        raise ValueError(f"Expresión matemática inválida o no soportada: {expr_str}")

def calcular_fracciones_parciales(expr_str):
    expr, x_sym = interpretar_expresion(expr_str)
    
    # Intentar separar en fracciones parciales
    fracciones = sp.apart(expr, x_sym)
    
    # Calcular la integral
    integral_res = sp.integrate(expr, x_sym)
    
    pasos = {
        'expr_original': expr,
        'fracciones': fracciones,
        'integral': integral_res
    }
    
    return pasos, expr, x_sym, integral_res, None, None, None, None

def generar_resultado_fracciones_imagen(expr, resultado_final, x_sym):
    import re
    fig, ax = plt.subplots(figsize=(8, 2.5))
    var_name = x_sym.name
    ltx_orig = sp.latex(expr)
    ltx_res = resultado_final if isinstance(resultado_final, str) else sp.latex(resultado_final)
    
    ltx_res = ltx_res.replace(r"\log", r"\ln")
    ltx_res = re.sub(r"\\ln{\\left\((.*?)\\right\)}", r"\\ln| \1 |", ltx_res)
    
    texto = rf"$\int {ltx_orig} \,d{var_name} = {ltx_res} + C$"
    
    bbox_props = dict(boxstyle="round,pad=0.8", fc="#D1E7DD", ec="#0F5132", lw=1.5)
    ax.text(0.5, 0.5, texto, fontsize=18, va='center', ha='center', color='#0F172A', bbox=bbox_props)
    
    ax.axis('off')
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0, 0, 0, 0))
    fig.tight_layout()
    
    return fig

def generar_procedimiento_fracciones_imagen(pasos, expr, x_sym, _1, _2, _3, _4, _5):
    import re
    var_name = x_sym.name
    ltx_orig = sp.latex(expr)
    
    num_orig, den_orig = sp.fraction(sp.cancel(expr))
    deg_num = sp.degree(num_orig, x_sym)
    deg_den = sp.degree(den_orig, x_sym)
    
    texto = rf"$\mathbf{{Calcule:}}$ $\int {ltx_orig} \,d{var_name}$" + "\n\n"
    
    caso = 1
    if deg_num >= deg_den:
        caso = 4
    else:
        _, factors = sp.factor_list(den_orig)
        is_irreducible_quad = len(factors) == 1 and sp.degree(factors[0][0], x_sym) == 2 and factors[0][1] == 1
        has_repeated = any(mult > 1 for f, mult in factors)
        if is_irreducible_quad:
            caso = 3
        elif has_repeated:
            caso = 2
        else:
            caso = 1
            
    if caso == 4:
        texto += rf"$\mathbf{{Paso\;1\;Verificar\;grados:}}$" + "\n"
        texto += rf"Grado del numerador ({deg_num}) $\geq$ grado del denominador ({deg_den})." + "\n"
        texto += rf"$\mathbf{{Se\;requiere\;división\;de\;polinomios\;primero.}}$" + "\n\n"
        
        q, r = sp.div(num_orig, den_orig, domain='QQ')
        
        texto += rf"$\mathbf{{Paso\;2\;Dividir\;}}$ ${sp.latex(num_orig)}$ entre ${sp.latex(den_orig)}$:" + "\n"
        texto += rf"$\quad {sp.latex(num_orig)} = ({sp.latex(den_orig)})({sp.latex(q)}) + {sp.latex(r)}$" + "\n\n"
        
        texto += rf"$\quad {ltx_orig} = {sp.latex(q)} + \frac{{{sp.latex(r)}}}{{{sp.latex(den_orig)}}}$" + "\n\n"
        
        texto += rf"$\mathbf{{Paso\;3\;Integrar\;término\;a\;término:}}$" + "\n"
        texto += rf"$\quad \int \left( {sp.latex(q)} + \frac{{{sp.latex(r)}}}{{{sp.latex(den_orig)}}} \right) \,d{var_name}$" + "\n\n"
        
        integral_res = pasos['integral']
        ltx_integral = sp.latex(integral_res).replace(r"\log", r"\ln")
        ltx_integral = re.sub(r"\\ln{\\left\((.*?)\\right\)}", r"\\ln| \1 |", ltx_integral)
        texto += rf"$\quad = {ltx_integral} + C$" + "\n"
        
    elif caso == 3:
        texto += rf"$\mathbf{{Paso\;1\;Separar\;en\;dos\;integrales}}$ (el numerador" + "\n"
        texto += rf"ya tiene la forma $Ax+B$ sobre un irreducible, no hace" + "\n"
        texto += rf"falta descomponer más):" + "\n\n"
        
        num_poly = sp.Poly(num_orig, x_sym)
        coeffs = num_poly.all_coeffs()
        if len(coeffs) == 2:
            coeff_x = coeffs[0]
            const = coeffs[1]
        elif len(coeffs) == 1:
            coeff_x = 0
            const = coeffs[0]
        else:
            coeff_x = 0
            const = num_orig
            
        int1_expr = coeff_x * x_sym / den_orig
        int2_expr = const / den_orig
        
        if coeff_x != 0 and const != 0:
            texto += rf"$\quad \int {ltx_orig} \,d{var_name} = \int {sp.latex(int1_expr)} \,d{var_name} + \int {sp.latex(int2_expr)} \,d{var_name}$" + "\n\n"
            texto += rf"$\mathbf{{Paso\;2\;Primera\;integral\;}}$ — sustitución $w = {sp.latex(den_orig)}$:" + "\n"
            res1 = sp.integrate(int1_expr, x_sym)
            ltx_res1 = sp.latex(res1).replace(r"\log", r"\ln")
            ltx_res1 = re.sub(r"\\ln{\\left\((.*?)\\right\)}", r"\\ln| \1 |", ltx_res1)
            texto += rf"$\quad \int {sp.latex(int1_expr)} \,d{var_name} = {ltx_res1}$" + "\n\n"
            texto += rf"$\mathbf{{Paso\;3\;Segunda\;integral\;}}$ — integral básica de tabla:" + "\n"
            res2 = sp.integrate(int2_expr, x_sym)
            texto += rf"$\quad \int {sp.latex(int2_expr)} \,d{var_name} = {sp.latex(res2)}$" + "\n\n"
            texto += rf"$\mathbf{{Paso\;4\;Sumar\;ambos\;resultados:}}$" + "\n"
        elif coeff_x != 0 and const == 0:
            texto += rf"$\quad \int {ltx_orig} \,d{var_name} = \int {sp.latex(int1_expr)} \,d{var_name}$" + "\n\n"
            texto += rf"$\mathbf{{Paso\;2\;Integral\;}}$ — sustitución $w = {sp.latex(den_orig)}$:" + "\n"
            res1 = sp.integrate(int1_expr, x_sym)
            ltx_res1 = sp.latex(res1).replace(r"\log", r"\ln")
            ltx_res1 = re.sub(r"\\ln{\\left\((.*?)\\right\)}", r"\\ln| \1 |", ltx_res1)
            texto += rf"$\quad \int {sp.latex(int1_expr)} \,d{var_name} = {ltx_res1}$" + "\n\n"
        elif coeff_x == 0 and const != 0:
            texto += rf"$\quad \int {ltx_orig} \,d{var_name} = \int {sp.latex(int2_expr)} \,d{var_name}$" + "\n\n"
            texto += rf"$\mathbf{{Paso\;2\;Integral\;}}$ — integral básica de tabla:" + "\n"
            res2 = sp.integrate(int2_expr, x_sym)
            texto += rf"$\quad \int {sp.latex(int2_expr)} \,d{var_name} = {sp.latex(res2)}$" + "\n\n"
            
        integral_res = pasos['integral']
        ltx_integral = sp.latex(integral_res).replace(r"\log", r"\ln")
        ltx_integral = re.sub(r"\\ln{\\left\((.*?)\\right\)}", r"\\ln| \1 |", ltx_integral)
        if coeff_x != 0 and const != 0:
            texto += rf"$\quad = {ltx_integral} + C$" + "\n"
        else:
            texto += rf"$\mathbf{{Resultado\;Final:}}$" + "\n"
            texto += rf"$\quad = {ltx_integral} + C$" + "\n"
            
    else:
        fracciones = pasos['fracciones']
        terms = fracciones.args if isinstance(fracciones, sp.Add) else [fracciones]
        
        letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
        letter_idx = 0
        sym_terms = []
        coef_vals = []
        
        for term in terms:
            n, d = sp.fraction(sp.factor(term))
            coeff, core_d = d.as_coeff_Mul()
            real_n = n / coeff
            if real_n.has(x_sym):
                sym_n = sp.Symbol(letters[letter_idx])*x_sym + sp.Symbol(letters[letter_idx+1])
                coef_vals.append((letters[letter_idx], real_n.coeff(x_sym)))
                coef_vals.append((letters[letter_idx+1], real_n.subs(x_sym, 0)))
                letter_idx += 2
            else:
                sym_n = sp.Symbol(letters[letter_idx])
                coef_vals.append((letters[letter_idx], real_n))
                letter_idx += 1
            sym_terms.append(sym_n / core_d)
            
        sym_expr = sum(sym_terms)
        ltx_sym_expr = sp.latex(sym_expr)
        
        eq_rhs = sp.Add(*[sp.cancel(t * den_orig) for t in sym_terms], evaluate=False)
        
        texto += rf"$\mathbf{{Paso\;1\;Descomponer}}$ "
        if caso == 2:
            texto += "(factor repetido):" + "\n"
        else:
            texto += ":" + "\n"
            
        texto += rf"$\quad {ltx_orig} = {ltx_sym_expr}$" + "\n\n"
        
        texto += rf"$\mathbf{{Paso\;2\;Multiplicar\;por\;el\;denominador\;común:}}$" + "\n"
        texto += rf"$\quad {sp.latex(num_orig)} = {sp.latex(eq_rhs)}$" + "\n\n"
        
        texto += rf"$\mathbf{{Paso\;3\;Hallar\;los\;coeficientes}}$ "
        if caso == 1:
            texto += "(valores convenientes de $x$):" + "\n"
        else:
            texto += ":" + "\n"
            
        coef_str = r" \quad ".join([f"{l} = {sp.latex(val)}" for l, val in coef_vals])
        texto += rf"$\quad {coef_str}$" + "\n\n"
        
        ltx_fracciones = sp.latex(pasos['fracciones'])
        texto += rf"$\mathbf{{Paso\;4\;Integrar\;cada\;término:}}$" + "\n"
        texto += rf"$\quad \int \left({ltx_fracciones}\right) \,d{var_name}$" + "\n\n"
        
        integral_res = pasos['integral']
        ltx_integral = sp.latex(integral_res).replace(r"\log", r"\ln")
        ltx_integral = re.sub(r"\\ln{\\left\((.*?)\\right\)}", r"\\ln| \1 |", ltx_integral)
        texto += rf"$\quad = {ltx_integral} + C$" + "\n"

    num_lines = texto.count('\n') + 2
    fig_height = max(5.0, num_lines * 1.0)
    
    fig, ax = plt.subplots(figsize=(13.0, fig_height))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    bbox_props = dict(boxstyle="round,pad=1.0", fc="#F8FAFC", ec="#10B981", lw=1.5)
    ax.text(0.5, 0.95, texto, fontsize=24, va='top', ha='center', ma='left', color='#0F172A', linespacing=2.0, bbox=bbox_props)
    
    ax.axis('off')
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0, 0, 0, 0))
    fig.tight_layout()
    
    return fig

def generar_figura_fracciones(expr, x_sym):
    import numpy as np
    fig, ax = plt.subplots(figsize=(8, 4.5))
    
    func = sp.lambdify(x_sym, expr, "numpy")
    
    a, b = -5, 5
    x_vals = np.linspace(a, b, 1000)
    
    y_vals = np.zeros_like(x_vals)
    for i, x_val in enumerate(x_vals):
        try:
            val = func(x_val)
            if np.isinf(val) or np.isnan(val) or abs(val) > 1000:
                y_vals[i] = np.nan
            else:
                y_vals[i] = val
        except:
            y_vals[i] = np.nan
            
    ax.plot(x_vals, y_vals, color='#10B981', linewidth=3, label=f'$f({x_sym.name})$', zorder=3)
    
    ax.axhline(0, color='#94A3B8', linewidth=1.2, alpha=0.8, zorder=1)
    ax.axvline(0, color='#94A3B8', linewidth=1.2, alpha=0.8, zorder=1)
    
    ax.grid(True, linestyle='-', alpha=0.5, color='#F1F5F9', zorder=0)
    
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#CBD5E1')
    ax.spines['bottom'].set_color('#CBD5E1')
    
    ax.set_title("Gráfica de la Función Racional", color='#1E293B', fontsize=16, fontweight='600', pad=15)
    ax.set_xlabel('Eje X', color='#475569', fontsize=11, fontweight='500')
    ax.set_ylabel('Eje Y ( f(x) )', color='#475569', fontsize=11, fontweight='500')
    
    # limits
    valid_y = y_vals[~np.isnan(y_vals)]
    if len(valid_y) > 0:
        y_min, y_max = np.nanpercentile(valid_y, 5), np.nanpercentile(valid_y, 95)
        rango_y = y_max - y_min if y_max != y_min else 2
        ax.set_ylim(y_min - rango_y * 0.3, y_max + rango_y * 0.3)
    else:
        ax.set_ylim(-10, 10)
        
    ax.set_xlim(a, b)
    
    legend = ax.legend(loc='best', frameon=True, facecolor='#FFFFFF', edgecolor='#E2E8F0', labelcolor='#1E293B', fontsize=11)
    legend.get_frame().set_alpha(0.85)
    
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0, 0, 0, 0))
    fig.tight_layout()
    return fig

