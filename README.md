# MiniLang

Interpréteur d'un mini-langage impératif écrit en **Python** avec **PLY** (Python Lex-Yacc), réalisé en cours de compilation.

## Ce que fait l'interpréteur
1. **Analyse lexicale** (`lexer.py`) : découpe le code en jetons (identifiants, nombres, opérateurs)
2. **Analyse syntaxique** (`parser.py`) : construit l'arbre syntaxique à partir de la grammaire (`ast_nodes.py`)
3. **Analyse sémantique** (`semantic.py`) : vérifie par exemple qu'une variable est déclarée avant d'être utilisée
4. **Interprétation** (`interpreter.py`) : évalue l'arbre et exécute le programme

L'exécution s'arrête avec un message clair à la première erreur syntaxique ou sémantique.

## Exemple
```c
int x;
int y;
x = 10;
y = (x + 5) * 2;
print(y);   // affiche 30
```

## Lancer
```bash
pip install ply
python main.py   # exécute code_3.txt ; code_1.txt et code_2.txt sont d'autres exemples
```
