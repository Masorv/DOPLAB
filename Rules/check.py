from pathlib import Path
import re
import sys

errors = 0
for path in Path('.').glob('*.cpp'):
    depth = 0
    block = False
    for num, line in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1):
        code = ''
        for token in re.findall(r'/\*|\*/|//|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|.', line):
            if block:
                if token == '*/':
                    block = False
            elif token == '/*':
                block = True
                code += ' '
            elif token == '//':
                break
            else:
                code += 'S' if token.startswith(('"', "'")) else token
        body = code.strip()
        if not body:
            continue
        expected = 2 * max(0, depth - int(body.startswith('}')))
        prefix = line[:len(line)-len(line.lstrip())]
        if prefix != ' ' * expected:
            print(f'{path}({num}): error STYLE01: expected {expected} spaces')
            errors += 1
        if re.search(r'\bwhile\(', code):
            print(f'{path}({num}): error STYLE02: missing space after while')
            errors += 1
        depth += code.count('{') - code.count('}')
sys.exit(int(errors > 0))
