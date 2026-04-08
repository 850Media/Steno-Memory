import sys
from pathlib import Path
try:
    import tiktoken
except ImportError:
    print('Install tiktoken: pip install tiktoken')
    sys.exit(1)
enc = tiktoken.get_encoding('cl100k_base')
for path in sorted(Path('.').rglob('*')):
    if path.is_file() and path.suffix in {'.md', '.txt', '.py'}:
        text = path.read_text(errors='ignore')
        print(f'{path}: {len(enc.encode(text))} tokens')
