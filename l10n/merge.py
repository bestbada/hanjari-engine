#!/usr/bin/env python3
# 우리 번역(ours)을 상류 po(target)에 덮어쓴다. 같은 msgctxt+msgid만, 우리 쪽이 번역돼 있으면 우리 것이 이긴다.
# 상류에 새 문자열이 생겨도 깨지지 않게 파일 통째 복사가 아니라 항목 단위로 합친다.
import sys, polib
ours_path, target_path = sys.argv[1], sys.argv[2]
ours = {(e.msgctxt, e.msgid): e for e in polib.pofile(ours_path) if e.translated() and not e.obsolete}
po = polib.pofile(target_path, wrapwidth=-1)
n = 0
for e in po:
    o = ours.get((e.msgctxt, e.msgid))
    if not o or e.obsolete:
        continue
    if e.msgid_plural:
        e.msgstr_plural = dict(o.msgstr_plural)
    else:
        e.msgstr = o.msgstr
    if 'fuzzy' in e.flags:
        e.flags.remove('fuzzy')
    n += 1
po.save(target_path)
print(f'{target_path}: {n}/{len(ours)} 적용')
