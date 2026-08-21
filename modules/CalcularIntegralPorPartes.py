import matplotlib.pyplot as plt
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
from typing import Any

def interpretar_expresion(expr_str: str) -> Any:
    try:
        expr_str_clean = expr_str.lower().strip()
        import re
        expr_str_clean = re.sub(r'\s*d[a-z]$', '', expr_str_clean)
        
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

def classify_integral(expr, x):
    has_exp = False
    has_trig_sin_cos = False
    
    def check_factors(expression):
        nonlocal has_exp, has_trig_sin_cos
        if isinstance(expression, sp.Mul):
            args = expression.args
        else:
            args = [expression]
            
        for arg in args:
            if arg.has(sp.exp) or (arg.is_Pow and not arg.base.has(x) and arg.exp.has(x)):
                has_exp = True
            if arg.has(sp.sin) or arg.has(sp.cos):
                has_trig_sin_cos = True

    if isinstance(expr, sp.Add):
        for term in expr.args:
            check_factors(term)
    else:
        check_factors(expr)
        
    if has_exp and has_trig_sin_cos:
        tipo = "Integral por Partes Cíclica"
        razon = "el producto de una función exponencial\ny una función trigonométrica (seno o coseno)"
        return tipo, razon, "A"
        
    tipo = "Integración por Partes Estándar"
    razon = "combinaciones de polinomios algebraicos\ncon logaritmos, exponenciales o trigonométricas"
    return tipo, razon, "B"

def get_ilate_score(term, x):
    if term.has(sp.asin) or term.has(sp.acos) or term.has(sp.atan) or term.has(sp.acot) or term.has(sp.asec) or term.has(sp.acsc):
        return 1, 'Inversa'
    if term.has(sp.log):
        return 2, 'Logarítmica'
    if term.has(x) and not (term.has(sp.sin) or term.has(sp.cos) or term.has(sp.tan) or term.has(sp.sec) or term.has(sp.csc) or term.has(sp.cot) or term.has(sp.exp) or (term.is_Pow and not term.base.has(x) and term.exp.has(x))):
        return 3, 'Algebraica'
    if term.has(sp.sin) or term.has(sp.cos) or term.has(sp.tan) or term.has(sp.sec) or term.has(sp.csc) or term.has(sp.cot):
        return 4, 'Trigonométrica'
    if term.has(sp.exp) or (term.is_Pow and not term.base.has(x) and term.exp.has(x)):
        return 5, 'Exponencial'
    return 6, 'Constante'

def choose_u_dv(expr, x):
    if isinstance(expr, sp.Mul):
        args = list(expr.args)
    else:
        args = [expr]
        
    best_score = 6
    best_arg = None
    best_name = ''
    
    for arg in args:
        if arg.has(x) or getattr(arg, 'is_number', False):
            score, name = get_ilate_score(arg, x)
            if score < best_score:
                best_score = score
                best_arg = arg
                best_name = name
                
    if best_arg is None or not best_arg.has(x):
        return sp.Integer(1), expr, 'Constante', 6
        
    u = best_arg
    dv = sp.simplify(expr / u)
    return u, dv, best_name, best_score

def solve_standard_parts(expr, x):
    pasos = []
    current_expr = expr
    terminos_resueltos = 0
    sign = 1
    iter_count = 1
    
    while True:
        if current_expr.is_rational_function(x) or current_expr.is_polynomial(x) or isinstance(current_expr, sp.Add):
            break
            
        u, dv, u_name, score = choose_u_dv(current_expr, x)
        
        if score >= 4 or u == 1 or u == current_expr:
            break
            
        v = sp.integrate(dv, x)
        if v.has(sp.Integral):
            break
            
        du = sp.diff(u, x)
        
        pasos.append({
            'iteracion': iter_count,
            'expr': current_expr,
            'u': u,
            'dv': dv,
            'du': du,
            'v': v,
            'u_name': u_name,
            'v_du': sp.simplify(v * du)
        })
        
        terminos_resueltos += sign * (u * v)
        sign = -sign
        
        current_expr = sp.simplify(v * du)
        iter_count += 1
        
        if iter_count > 5:
            break
            
    integral_final = sp.integrate(current_expr, x)
    resultado = terminos_resueltos + sign * integral_final
    
    pasos.append({
        'tipo': 'final',
        'expr_restante': current_expr,
        'integral_restante': integral_final,
        'resultado': sp.simplify(resultado)
    })
    
    return pasos

def choose_u_dv_cyclic(expr, x):
    if isinstance(expr, sp.Mul):
        args = list(expr.args)
    else:
        args = [expr]
        
    u = sp.Integer(1)
    for arg in args:
        if arg.has(sp.exp) or (arg.is_Pow and not arg.base.has(x) and arg.exp.has(x)):
            u = u * arg
            
    if u == 1:
        u = args[0]
        
    dv = sp.simplify(expr / u)
    return u, dv, 'Exponencial', 5

def solve_cyclic_parts(expr, x):
    pasos = []
    
    u1, dv1, _, _ = choose_u_dv_cyclic(expr, x)
    du1 = sp.diff(u1, x)
    v1 = sp.integrate(dv1, x)
    v_du1 = sp.simplify(v1 * du1)
    
    pasos.append({
        'iteracion': 1,
        'u': u1, 'dv': dv1, 'du': du1, 'v': v1,
        'v_du': v_du1
    })
    
    expr2 = v_du1
    u2, dv2, _, _ = choose_u_dv_cyclic(expr2, x)
    du2 = sp.diff(u2, x)
    v2 = sp.integrate(dv2, x)
    v_du2 = sp.simplify(v2 * du2)
    
    pasos.append({
        'iteracion': 2,
        'u': u2, 'dv': dv2, 'du': du2, 'v': v2,
        'v_du': v_du2
    })
    
    k = sp.simplify(v_du2 / expr)
    uv_sum = sp.expand(u1 * v1 - u2 * v2)
    resultado_final = sp.together(uv_sum / (1 - k))
    
    k_val = 1 - k
    if k_val == 2:
        resultado_final_str = rf"\frac{{{sp.latex(uv_sum)}}}{{2}}"
    else:
        resultado_final_str = rf"\frac{{{sp.latex(uv_sum)}}}{{{sp.latex(k_val)}}}"
    
    pasos.append({
        'iteracion': 3,
        'k': k,
        'uv_sum': uv_sum,
        'resultado_final_str': resultado_final_str,
        'resultado_final': resultado_final
    })
    
    return pasos

def calcular_integral_por_partes(u_str, dv_str):
    u_expr, u_var = interpretar_expresion(u_str)
    dv_expr, dv_var = interpretar_expresion(dv_str)
    
    x_sym = u_var if u_var.name != 'x' else dv_var
    if not x_sym:
        x_sym = sp.Symbol('x')
        
    expr = sp.simplify(u_expr * dv_expr)
    
    tipo_integral, razon, condicion = classify_integral(expr, x_sym)
    clasificacion_info = (tipo_integral, razon, condicion)
    
    if condicion == "A":
        pasos = solve_cyclic_parts(expr, x_sym)
        resultado_final = pasos[-1]['resultado_final_str']
        resultado_final_expr = pasos[-1]['resultado_final']
    else:
        pasos = solve_standard_parts(expr, x_sym)
        resultado_final = pasos[-1]['resultado']
        resultado_final_expr = pasos[-1]['resultado']
        
    return clasificacion_info, pasos, expr, x_sym, resultado_final, resultado_final_expr, None, None

def generar_resultado_partes_imagen(expr, resultado_final, x_sym):
    fig, ax = plt.subplots(figsize=(8, 2.5))
    var_name = x_sym.name
    ltx_orig = sp.latex(expr)
    ltx_res = resultado_final if isinstance(resultado_final, str) else sp.latex(resultado_final)
    
    texto = rf"$\mathbf{{Resultado:}}$" + "\n\n"
    texto += rf"$\int {ltx_orig} \,d{var_name} = {ltx_res} + C$"
    
    bbox_props = dict(boxstyle="round,pad=0.8", fc="#F8FAFC", ec="#3B82F6", lw=1.5)
    ax.text(0.5, 0.5, texto, fontsize=18, va='center', ha='center', color='#0F172A', bbox=bbox_props)
    
    ax.axis('off')
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0, 0, 0, 0))
    fig.tight_layout()
    
    return fig

def generar_procedimiento_partes_imagen(clasificacion_info, pasos, expr, x_sym, _1, _2, _3, _4):
    tipo_integral, razon, condicion = clasificacion_info
    
    var_name = x_sym.name
    ltx_orig = sp.latex(expr)
    
    texto = rf"$\mathbf{{Análisis\;y\;Detección:}}$" + "\n"
    texto += rf"He detectado que esta es una {tipo_integral} porque" + "\n"
    texto += rf"contiene {razon}." + "\n\n"
    
    texto += rf"$\mathbf{{Calcule:}}$ $\int {ltx_orig} \,d{var_name}$" + "\n\n"
    
    if condicion == "A":
        p1 = pasos[0]
        p2 = pasos[1]
        p3 = pasos[2]
        
        texto += rf"$\mathbf{{Paso\;1:}}$ Asignamos $I = \int {ltx_orig} \,d{var_name}$ y aplicamos partes." + "\n"
        texto += rf"Elegimos $u$ y $dv$:" + "\n"
        texto += rf"$\quad u = {sp.latex(p1['u'])} \quad\quad dv = {sp.latex(p1['dv'])} \,d{var_name}$" + "\n"
        texto += rf"$\quad du = {sp.latex(p1['du'])} \,d{var_name} \quad\quad v = {sp.latex(p1['v'])}$" + "\n"
        
        uv1_str = rf"\left({sp.latex(p1['u'])}\right)\left({sp.latex(p1['v'])}\right)" if isinstance(p1['u'], sp.Add) else rf"{sp.latex(p1['u'])}{sp.latex(p1['v'])}"
        texto += rf"$\quad I = {uv1_str} - \int \left({sp.latex(p1['v_du'])}\right) \,d{var_name}$" + "\n\n"
        
        texto += rf"$\mathbf{{Paso\;2:}}$ Aplicamos partes nuevamente a la nueva integral." + "\n"
        texto += rf"$\quad u = {sp.latex(p2['u'])} \quad\quad dv = {sp.latex(p2['dv'])} \,d{var_name}$" + "\n"
        texto += rf"$\quad du = {sp.latex(p2['du'])} \,d{var_name} \quad\quad v = {sp.latex(p2['v'])}$" + "\n"
        
        uv2_str = rf"\left({sp.latex(p2['u'])}\right)\left({sp.latex(p2['v'])}\right)" if isinstance(p2['u'], sp.Add) else rf"{sp.latex(p2['u'])}{sp.latex(p2['v'])}"
        texto += rf"$\quad I = {uv1_str} - \left( {uv2_str} - \int \left({sp.latex(p2['v_du'])}\right) \,d{var_name} \right)$" + "\n\n"
        
        k_ltx = sp.latex(p3['k'])
        
        texto += rf"$\mathbf{{Paso\;3:}}$ Identificamos que la integral original $I$ ha vuelto a aparecer." + "\n"
        texto += rf"$\quad I = {sp.latex(p3['uv_sum'])} + \int \left({sp.latex(p2['v_du'])}\right) \,d{var_name}$" + "\n"
        
        if p3['k'] == -1:
            texto += rf"$\quad I = {sp.latex(p3['uv_sum'])} - I$" + "\n\n"
            texto += rf"$\mathbf{{Paso\;4:}}$ Movemos $I$ al lado izquierdo y despejamos." + "\n"
            texto += rf"$\quad 2I = {sp.latex(p3['uv_sum'])}$" + "\n\n"
            texto += rf"$\mathbf{{Paso\;5:}}$ Y finalmente, divides todo por dos:" + "\n"
        else:
            k_val = 1 - p3['k']
            texto += rf"$\quad I = {sp.latex(p3['uv_sum'])} + ({k_ltx})I$" + "\n\n"
            texto += rf"$\mathbf{{Paso\;4:}}$ Movemos $I$ al lado izquierdo y despejamos." + "\n"
            texto += rf"$\quad I - ({k_ltx})I = {sp.latex(p3['uv_sum'])}$" + "\n"
            texto += rf"$\quad ({sp.latex(k_val)})I = {sp.latex(p3['uv_sum'])}$" + "\n\n"
            texto += rf"$\mathbf{{Paso\;5:}}$ Y finalmente, divides todo por {sp.latex(k_val)}:" + "\n"
            
        texto += rf"$\quad I = {p3['resultado_final_str']} + C$" + "\n"
        
    else:
        integral_acumulada = rf"\int {ltx_orig} \,d{var_name}"
        
        for i, paso in enumerate(pasos):
            if 'tipo' in paso and paso['tipo'] == 'final':
                texto += rf"$\mathbf{{Paso\;{i+1}:}}$ Resolvemos la integral directa final." + "\n"
                texto += rf"$\quad \int \left({sp.latex(paso['expr_restante'])}\right) \,d{var_name} = {sp.latex(paso['integral_restante'])}$" + "\n\n"
                texto += rf"$\mathbf{{Resultado\;Final:}}$" + "\n"
                texto += rf"$\quad {integral_acumulada} = {sp.latex(paso['resultado'])} + C$" + "\n"
            else:
                texto += rf"$\mathbf{{Paso\;{i+1}:}}$ Usamos ILATE. Elegimos $u$ ({paso['u_name']}):" + "\n"
                texto += rf"$\quad u = {sp.latex(paso['u'])} \quad\quad dv = {sp.latex(paso['dv'])} \,d{var_name}$" + "\n"
                texto += rf"$\quad du = {sp.latex(paso['du'])} \,d{var_name} \quad\quad v = {sp.latex(paso['v'])}$" + "\n"
                
                uv_str = rf"\left({sp.latex(paso['u'])}\right)\left({sp.latex(paso['v'])}\right)" if isinstance(paso['u'], sp.Add) else rf"{sp.latex(paso['u'])}{sp.latex(paso['v'])}"
                v_du_ltx = sp.latex(paso['v_du'])
                texto += rf"Aplicando $\int u\,dv = u\,v - \int v\,du$:" + "\n"
                texto += rf"$\quad \to {uv_str} - \int \left({v_du_ltx}\right) \,d{var_name}$" + "\n\n"

    num_lines = texto.count('\n') + 2
    fig_height = max(3.5, num_lines * 0.75)
    
    fig, ax = plt.subplots(figsize=(11.0, fig_height))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    bbox_props = dict(boxstyle="round,pad=1.0", fc="#F8FAFC", ec="#3B82F6", lw=1.5)
    ax.text(0.5, 0.95, texto, fontsize=19, va='top', ha='center', ma='left', color='#0F172A', linespacing=2.4, bbox=bbox_props)
    
    ax.axis('off')
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0, 0, 0, 0))
    fig.tight_layout()
    
    return fig

def generar_grafica_partes(expr, resultado_final, x_sym):
    import numpy as np
    import matplotlib.pyplot as plt
    
    # Lambdify the expressions to evaluate them numerically
    f_lambdified = sp.lambdify(x_sym, expr, modules=['numpy', 'math'])
    F_lambdified = sp.lambdify(x_sym, resultado_final, modules=['numpy', 'math'])
    
    fig, ax = plt.subplots(figsize=(8, 4.5))
    
    # Default range [-5, 5] for indefinite integrals
    x_vals = np.linspace(-5, 5, 400)
    
    # Evaluate integrand f(x)
    try:
        y_f = f_lambdified(x_vals)
        if np.isscalar(y_f):
            y_f = np.full_like(x_vals, float(y_f))
    except Exception:
        y_f = np.array([f_lambdified(val) for val in x_vals])
        
    # Evaluate antiderivative F(x)
    try:
        y_F = F_lambdified(x_vals)
        if np.isscalar(y_F):
            y_F = np.full_like(x_vals, float(y_F))
    except Exception:
        y_F = np.array([F_lambdified(val) for val in x_vals])
        
    # Plot both functions
    ax.plot(x_vals, y_f, color='#F472B6', linewidth=2.5, label=f'Integrando: $f({x_sym.name})$', zorder=3)
    ax.plot(x_vals, y_F, color='#3B82F6', linewidth=2.5, linestyle='--', label=f'Resultado: $F({x_sym.name})$', zorder=3)
    
    # Styling
    ax.axhline(0, color='#94A3B8', linewidth=1.2, alpha=0.8, zorder=1)
    ax.axvline(0, color='#94A3B8', linewidth=1.2, alpha=0.8, zorder=1)
    ax.grid(True, linestyle='-', alpha=0.5, color='#F1F5F9', zorder=0)
    
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#CBD5E1')
    ax.spines['bottom'].set_color('#CBD5E1')
    
    ax.set_title("Gráfica de Funciones (Indefinida)", color='#1E293B', fontsize=16, fontweight='600', pad=15)
    ax.set_xlabel(f'Eje {x_sym.name.upper()}', color='#475569', fontsize=11, fontweight='500')
    ax.set_ylabel('Eje Y', color='#475569', fontsize=11, fontweight='500')
    
    ax.tick_params(axis='x', colors='#475569', labelsize=10)
    ax.tick_params(axis='y', colors='#475569', labelsize=10)
    
    legend = ax.legend(loc='best', frameon=True, facecolor='#FFFFFF', edgecolor='#E2E8F0', labelcolor='#1E293B', fontsize=11)
    legend.get_frame().set_alpha(0.85)
    
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0, 0, 0, 0))
    
    return fig

