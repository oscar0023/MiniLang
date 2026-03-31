from ast_nodes import *

def check(program):
    symbols = set()
    has_error = False

    def check_expr(expr):
        nonlocal has_error
        if isinstance(expr, Var):
            if expr.name not in symbols:
                print(f"Erreur sémantique : '{expr.name}' non déclarée")
                has_error = True
        elif isinstance(expr, BinOp):
            check_expr(expr.left)
            check_expr(expr.right)

    for stmt in program.statements:
        if isinstance(stmt, Decl):
            if stmt.name in symbols:
                print(f"Erreur sémantique : '{stmt.name}' déjà déclarée")
                has_error = True
            else:
                symbols.add(stmt.name)

        elif isinstance(stmt, Assign):
            if stmt.name not in symbols:
                print(f"Erreur sémantique : '{stmt.name}' non déclarée")
                has_error = True
            check_expr(stmt.expr)

        elif isinstance(stmt, Print):
            if stmt.name not in symbols:
                print(f" Erreur sémantique : '{stmt.name}' non déclarée")
                has_error = True

    return not has_error