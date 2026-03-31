from parser import parser, has_syntax_error
from semantic import check
from interpreter import execute

def run(code):
    global has_syntax_error
    has_syntax_error = False

    ast = parser.parse(code)

    if has_syntax_error or ast is None:
        print("Arrêt : erreurs syntaxiques détectées")
        return

    if not check(ast):
        print("Arrêt : erreurs sémantiques détectées")
        return

    execute(ast)

try:
    with open("code_3.txt", "r") as f:
        code = f.read()

    print("=== Exécution du fichier code_3.txt ===")
    run(code)
except FileNotFoundError:
    print("Fichier code_2.txt introuvable")