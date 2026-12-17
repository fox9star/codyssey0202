# Team Workflow Guidelines (실전 체크리스트)

## 1. 작업 시작 전 체크리스트
- `git checkout main && git pull origin main`으로 기준 브랜치를 최신 상태로 맞춘다.
- 담당 이슈 번호(`#번호`)를 확인한 뒤 `feature/<name>-<topic>` 브랜치를 생성한다.
- 작업 파일이 다른 팀원의 PR과 겹치는지 사전 공유한다.

## 2. 작업 중 규칙
- 한 커밋에는 하나의 논리적 변경만 담고 금지 커밋 메시지(`wip`, `update`, `fix` 단독)를 피한다.
- 로컬에서 미처 정리하지 못한 커밋은 Push 전에 `--amend` 또는 `reset --soft`로 정돈한다.

## 3. PR 제출 전 최종 검증 체크리스트
- 변경 파일과 커밋 메시지를 `git log --oneline main..HEAD`로 점검한다.
- `python src/team_directory.py --check`를 실행해 팀 프로필 검증이 통과하는지 확인한다.
- PR 본문에 What / Why / How 및 `Closes #이슈번호`를 반드시 포함한다.
