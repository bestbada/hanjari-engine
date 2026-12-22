#!/usr/bin/env python3
# 우리 번역(ours)을 상류 po(target)에 합친다. 같은 msgctxt+msgid는 우리 것이 이기고,
# 상류 po에 없는 항목(엔진 소스가 번역 저장소보다 새것이라 빠진 문자열)은 끝에 추가한다.
# 상류에 새 문자열이 생겨도 깨지지 않게 파일 통째 복사가 아니라 항목 단위로 합친다.
import sys, polib
ours_path, target_path = sys.argv[1], sys.argv[2]
ours = {(e.msgctxt, e.msgid): e for e in polib.pofile(ours_path) if e.translated() and not e.obsolete}
po = polib.pofile(target_path, wrapwidth=-1)
n = 0
for e in po:
    o = ours.pop((e.msgctxt, e.msgid), None)
    if not o or e.obsolete:
        continue
    if e.msgid_plural:
        e.msgstr_plural = dict(o.msgstr_plural)
    else:
        e.msgstr = o.msgstr
    if 'fuzzy' in e.flags:
        e.flags.remove('fuzzy')
    n += 1
for o in ours.values():
    po.append(o)
po.save(target_path)
print(f'{target_path}: 덮어씀 {n}, 추가 {len(ours)}')
