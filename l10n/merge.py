#!/usr/bin/env python3
# 우리 번역(ours)을 상류 po(target)에 합친다. 같은 msgctxt+msgid는 우리 것이 이기고,
# 상류 po에 없는 항목(엔진 소스가 번역 저장소보다 새것이라 빠진 문자열)은 추가한다.
# xcu 항목(#: 파일.xcu)은 같은 파일 묶음 바로 뒤에 넣는다: l10ntools(merge.cxx)는 #:로 파일을 가리고,
# 그 파일 항목이 이어진 구간만 읽기 때문에 파일 끝에 붙이면 무시된다.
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
    src = o.occurrences[0][0] if o.occurrences else None
    if src and src.endswith('.xcu'):
        # 원문이 바뀐 명령: 상류의 옛 원문 항목을 뺀다. 같은 자리가 둘이면 엔진 빌드가 "Duplicate entry"로 멈춘다
        for e in [e for e in po if e.msgctxt == o.msgctxt]:
            po.remove(e)
    last = max((i for i, e in enumerate(po) if src and e.occurrences and e.occurrences[0][0] == src), default=None)
    if last is None:
        po.append(o)
    else:
        po.insert(last + 1, o)
xcu = [e.msgctxt for e in po if not e.obsolete and e.occurrences and e.occurrences[0][0].endswith('.xcu')]
dup = {c for c in xcu if xcu.count(c) > 1} if len(set(xcu)) != len(xcu) else set()
if dup:
    sys.exit(f'{target_path}: 같은 자리 중복 {sorted(dup)}')
po.save(target_path)
print(f'{target_path}: 덮어씀 {n}, 추가 {len(ours)}')
