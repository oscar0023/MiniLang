from ast_nodes import *

def eval_expr(expr, env):
    if isinstance(expr, Num):
        return expr.value
    elif isinstance(expr, Var):
        return env[expr.name]
    elif isinstance(expr, BinOp):
        left = eval_expr(expr.left, env)
        right = eval_expr(expr.right, env)

        if expr.op == '+':
            return left + right
        elif expr.op == '-':
            return left - right
        elif expr.op == '*':
            return left * right
        elif expr.op == '/':
            return left // right

def execute(program):
    env = {}

    for stmt in program.statements:
        if isinstance(stmt, Decl):
            env[stmt.name] = 0

        elif isinstance(stmt, Assign):
            env[stmt.name] = eval_expr(stmt.expr, env)

        elif isinstance(stmt, Print):
            print(env[stmt.name])