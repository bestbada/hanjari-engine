#!/bin/bash
# 사용: l10n/apply.sh <online 소스 폴더>   (예: /mnt/w/co)
# 엔진 빌드(autogen) 전에 돌린다.
# 1) LibreOffice 번역 저장소의 한국어만 engine/translations에 받는다.
#    이것이 없으면 엔진 configure가 --with-lang의 ko를 버리고 en-US로 빌드하며,
#    browser의 l10n/uno/ko.json도 빈 파일이 된다.
# 2) 이 저장소의 한국어 번역을 상류 po에 합친다.
set -euo pipefail
CO=$1
HERE=$(cd "$(dirname "$0")" && pwd)
TR_BRANCH=${TR_BRANCH:-distro/collabora/co-26.04}  # 엔진 버전(configure.ac AC_INIT)과 맞춘다
if [ ! -f "$CO/engine/translations/README" ]; then
  git clone -q --depth 1 --filter=blob:none --sparse -b "$TR_BRANCH" \
    https://github.com/LibreOffice/translations "$CO/engine/translations"
  git -C "$CO/engine/translations" sparse-checkout init --cone
  git -C "$CO/engine/translations" sparse-checkout set source/ko
fi
# configure는 README 유무로 번역 저장소를 판단한다
test -f "$CO/engine/translations/README" || { echo "engine/translations/README 없음: ko가 빌드에서 빠진다" >&2; exit 1; }
# 엔진: ko/engine/ 아래 파일은 source/ko/ 아래 같은 경로의 po에 합친다(우리가 채우거나 용어를 바꾼 항목만 들어 있다)
(cd "$HERE/ko/engine" && find . -name '*.po' | sort) | while read -r rel; do
  t="$CO/engine/translations/source/ko/${rel#./}"
  if [ -f "$t" ]; then python3 "$HERE/merge.py" "$HERE/ko/engine/$rel" "$t"; else echo "상류에 없음(건너뜀): $rel" >&2; fi
done
for f in ui help descriptions; do
  python3 "$HERE/merge.py" "$HERE/ko/browser/$f-ko.po" "$CO/browser/po/$f-ko.po"
done
