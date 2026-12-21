s = 'مبانی و تظاهرات بالینی خونریزی گوارشی'
out = ''.join(ch for ch in s if not ('\u0640' <= ch <= '\u0652'))
print(repr(s))
print(repr(out))
print([hex(ord(ch)) for ch in s])
