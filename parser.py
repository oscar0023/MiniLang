import ply.yacc as yacc
from lexer import tokens
from ast_nodes import *


has_syntax_error = False

precedence = (
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE'),
)

def p_program(p):
    '''program : program statement
               | statement'''
    if len(p) == 3:
        p[0] = Program(p[1].statements + [p[2]])
    else:
        p[0] = Program([p[1]])

def p_statement_decl(p):
    'statement : INT ID SEMICOLON'
    p[0] = Decl(p[2])

def p_statement_assign(p):
    'statement : ID EQUALS expression SEMICOLON'
    p[0] = Assign(p[1], p[3])

def p_statement_print(p):
    'statement : PRINT LPAREN ID RPAREN SEMICOLON'
    p[0] = Print(p[3])

def p_expression_binop(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression'''
    p[0] = BinOp(p[1], p[2], p[3])

def p_expression_number(p):
    'expression : NUMBER'
    p[0] = Num(p[1])

def p_expression_id(p):
    'expression : ID'
    p[0] = Var(p[1])

def p_expression_group(p):
    'expression : LPAREN expression RPAREN'
    p[0] = p[2]

def p_error(p):
    global has_syntax_error
    has_syntax_error = True

    if p:
        print(f"Erreur syntaxique près de '{p.value}' (ligne {p.lineno})")
    else:
        print("Erreur syntaxique : fin de fichier inattendue")

parser = yacc.yacc()