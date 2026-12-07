# whisper-cli -ml 1 -sow -oj JSON -> src/words.json [{t, e, x}] for the voice sync in soal.ts
import json, re, sys
FIX = {'like.': 'Like!', 'like': 'Like!', 'subscribe.': 'Subscribe!', 'subscribe': 'Subscribe!', '1.': '1!'}  # whisper spelling -> on-screen spelling

# Number words -> digits, so "lima puluh enam" becomes one word "56" (soal.ts and the subtitle pills need digits).
UNIT = dict(nol=0, satu=1, dua=2, tiga=3, empat=4, lima=5, enam=6, tujuh=7, delapan=8, sembilan=9)
SE = dict(sepuluh=10, sebelas=11, seratus=100, seribu=1000)
MUL = {'belas', 'puluh', 'ratus', 'ribu'}

def merge_numbers(words):
    out, run = [], []  # run = number words of the number being read
    def flush():
        if not run:
            return
        total = cur = 0
        for k in (re.sub(r'\W+$', '', w['x'].lower()) for w in run):
            if k in UNIT: cur += UNIT[k]
            elif k == 'seribu': total += 1000
            elif k in SE: cur += SE[k]
            elif k == 'belas': cur += 10
            elif k == 'puluh': cur += (cur % 10) * 9
            elif k == 'ratus': cur *= 100
            elif k == 'ribu': total, cur = total + cur * 1000, 0
        tail = re.search(r'\W*$', run[-1]['x']).group()
        out.append({'t': run[0]['t'], 'e': run[-1]['e'], 'x': f'{total + cur}{tail}'})
        run.clear()
    for w in words:
        k = re.sub(r'\W+$', '', w['x'].lower())
        if k not in UNIT and k not in SE and k not in MUL:
            flush(); out.append(w); continue
        prev = re.sub(r'\W+$', '', run[-1]['x'].lower()) if run else None
        # two plain numbers in a row ("tiga dua satu") are separate numbers, not one
        if prev is not None and k not in MUL and (prev in UNIT or prev in ('sepuluh', 'sebelas', 'belas')):
            flush()
        if k in MUL and not run:  # stray "puluh" with nothing before it: leave as text
            out.append(w); continue
        run.append(w)
        if re.search(r'\W$', w['x']):  # punctuation closes the number
            flush()
    flush()
    return out

def _n(s):
    return ' '.join(w['x'] for w in merge_numbers([{'t': i, 'e': i, 'x': x} for i, x in enumerate(s.split())]))
assert _n('lima puluh enam? atau lima puluh empat?') == '56? atau 54?'
assert _n('tiga, dua, satu!') == '3, 2, 1!' and _n('tiga dua satu') == '3 2 1'
assert _n('seratus empat puluh empat dibagi dua belas') == '144 dibagi 12'
assert _n('seribu dua ratus sebelas') == '1211' and _n('tujuh dikali delapan') == '7 dikali 8'

if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    words = []
    for s in json.load(open(src))['transcription']:
        x = s['text'].strip()
        if x:
            words.append({'t': s['offsets']['from'] / 1000, 'e': s['offsets']['to'] / 1000, 'x': x})
    words = [dict(w, x=FIX.get(w['x'].lower(), w['x'])) for w in merge_numbers(words)]
    assert words, 'transkrip kosong'
    json.dump(words, open(out, 'w'), ensure_ascii=False)
    print(len(words), 'kata, suara selesai di', words[-1]['e'])
