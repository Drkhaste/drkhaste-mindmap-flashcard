import re, os
BASE = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI'
text = open(os.path.join(BASE, 'mindmap-gallbladder-disorders.md'), encoding='utf-8').read()
lines = text.splitlines()
print('first line:', repr(lines[0][:80]))
print('last line:', repr(lines[-1][:80]))
print('blank lines at start:', text.startswith('\n'))
heads = [(i+1, l) for i, l in enumerate(lines) if re.match(r'^#{1,6} ', l)]
long_titles = [(n, l) for n, l in heads if len(l.split()) > 8]
print('headings:', len(heads), 'longer than 8 words:', len(long_titles))
for n, l in long_titles[:10]:
    print(' ', n, l[:100])
print('separator lines:', len(re.findall(r'^--- نقشه:.*\| both$', text, re.M)))
print('map titles unique:', len(set(re.findall(r'^--- نقشه: (.*?) \| both$', text, re.M))))
print('nodes (hash headings):', len(heads))
print('contains مبحث count:', len(re.findall(r'^### مبحث: ', text, re.M)))
print('contains "--- نقشه" inside body? check none start with --- other than separators:',
      len([l for l in lines if l.startswith('---') and not l.startswith('--- نقشه:')]))
print('http/url:', 'http' in text, 'image:', '![' in text, 'html tag:', bool(re.search(r'<[A-Za-z][^>]*>', text)))