#!/usr/bin/env python3
"""gen.py - the grammars and language configurations of the Visual Studio
extension, from vscode-limbo's.

python3 gen.py [vscode-limbo]     writes src/Grammars/*.tmLanguage.json and
				  src/*-language-configuration.json
python3 gen.py -c [vscode-limbo]  checks they are what it would write

Visual Studio reads the TextMate grammars as VS Code does and its own
language configuration in VS Code's form. What it adds: the file types
each grammar is for (a VS Code extension says so in its package.json,
Visual Studio reads them from the grammar), and its first line where
that decides it.
"""
import json, os, sys

LANGS = [
	# grammar, its language configuration, fileTypes, firstLineMatch
	('limbo', 'language-configuration.json', ['b'], r'^\s*implement\s+[A-Za-z_]\w*\s*;'),
	('inferno-sh', 'language-configuration-sh.json', [], r'^#!\s*/dis/sh'),
	('mk', 'language-configuration-mk.json', ['mkfile', 'mkconfig'], None),
]

def outputs(src):
	for name, conf, types, first in LANGS:
		g = json.load(open(os.path.join(src, 'syntaxes', name + '.tmLanguage.json')))
		g.pop('$schema', None)
		out = {'name': g['name'], 'scopeName': g['scopeName']}
		if types:
			out['fileTypes'] = types
		if first:
			out['firstLineMatch'] = first
		out['comment'] = (g.get('comment', '') + ' Made by gen.py from vscode-limbo\'s '
			'syntaxes/' + name + '.tmLanguage.json.').strip()
		for k, v in g.items():
			if k not in out:
				out[k] = v
		yield 'src/Grammars/%s.tmLanguage.json' % name, json.dumps(out, indent='\t', ensure_ascii=False) + '\n'
		c = open(os.path.join(src, conf), encoding='utf-8').read()
		yield 'src/%s-language-configuration.json' % name, c if c.endswith('\n') else c + '\n'

def main():
	a = sys.argv[1:]
	check = a[:1] == ['-c']
	if check:
		a = a[1:]
	here = os.path.dirname(os.path.abspath(__file__))
	src = a[0] if a else os.path.join(here, '..', 'vscode-limbo')
	bad = 0
	for path, text in outputs(src):
		p = os.path.join(here, path)
		if check:
			if not os.path.exists(p) or open(p, encoding='utf-8').read() != text:
				print('gen.py: %s is not what vscode-limbo makes (run python3 gen.py)' % path)
				bad = 1
		else:
			os.makedirs(os.path.dirname(p), exist_ok=True)
			open(p, 'w', encoding='utf-8', newline='\n').write(text)
			print(path)
	sys.exit(bad)

main()
