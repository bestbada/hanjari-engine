# collabora-android-build

Collabora Online(MPL 2.0) 공개 소스를 안드로이드(arm64)용으로 빌드해 보는 시험 저장소.
소스는 https://github.com/CollaboraOnline/online.mirror 에서 받는다. 이 저장소에는 빌드 스크립트만 있다.

Windows판은 `patches/`를 적용한 뒤 `windows-patches/`를 번호 순서로 적용한다.

## 라이선스
- 이 저장소의 패치, 번역, 빌드 설정은 Mozilla Public License 2.0이다. 전문은 [LICENSE](LICENSE).
- 예외: `patches/`의 0013, 0099, 0174, 0176, 0184, 0188, 0305가 넣는 아이콘(각 패치의 `browser/images/LICENSE-hanjari-icons.md` 표에 적힌 것)은 (c) Copyright Ascensio System SIA, [CC BY-SA 4.0](http://creativecommons.org/licenses/by-sa/4.0/legalcode)이다. 파일로 나누고 색을 고쳤으며, 자세한 내용은 그 패치 안의 라이선스 파일에 있다.
- 빌드가 내려받는 원본 소스와 그 부품은 각자의 라이선스를 따른다.
