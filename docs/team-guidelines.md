# Team Workflow Guidelines (초안)

## 1. 작업 시작 전 체크리스트
- `git checkout main && git pull origin main`으로 기준 브랜치를 최신 상태로 맞춘다.
- 담당 이슈 번호를 확인한 뒤 `feature/<name>-<topic>` 브랜치를 생성한다.

## 2. 작업 중 규칙
- 한 커밋에는 하나의 논리적 변경만 담는다.
- 로컬에서 미처 정리하지 못한 커밋은 Push 전에 `--amend` 또는 `reset --soft`로 정돈한다.

## 3. PR 제출 전 체크리스트
- 변경 파일과 커밋 메시지를 `git log --oneline`으로 점검한다.
- PR 본문에 What / Why / How 및 `Closes #이슈번호`를 반드시 적는다.
