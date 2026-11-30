"""Arma voces/indice.json con los tiempos por palabra de cada narración.
Uso: python3 -I narr_index.py <dir narr> <voz> <id> [<id> ...]"""
import json, re, sys, os
N, voz, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
def sig(t):
    h = 5381
    b = t.encode('utf-16-le')
    for i in range(0, len(b), 2):
        h = ((h * 33) ^ (b[i] | (b[i+1] << 8))) & 0xffffffff
    s, n = '', h
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    while True:
        s = digits[n % 36] + s; n //= 36
        if n == 0: return s
ip = os.path.join(N, 'voces', 'indice.json')
idx = json.load(open(ip)) if os.path.exists(ip) else {}
for gid in ids:
    raw = json.load(open(os.path.join(N, f'{gid}_raw.json')))
    texts, full, al = raw['texts'], raw['full'], raw['al']
    chars, st, en = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']
    assert ''.join(chars) == full, 'la alineación no coincide con el texto'
    pos, escenas = 0, []
    for t in texts:
        start = full.index(t, pos); ws = []
        for m in re.finditer(r'\S+', t):
            a, b = start + m.start(), start + m.end() - 1
            ws.append([round(st[a], 3), round(en[b], 3)])
        escenas.append(ws); pos = start + len(t)
    idx[gid] = {'voz': voz, 'archivo': f'voces/{gid}.mp3', 'firma': sig('\n'.join(texts)), 'dur': round(en[-1], 3), 'escenas': escenas}
    print(gid, len(escenas), 'escenas', idx[gid]['dur'], 's', idx[gid]['firma'])
json.dump(idx, open(ip, 'w'), ensure_ascii=False)
