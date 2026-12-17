# Team Workflow Guide (표준 협업 절차)

> `team-guidelines.md` 초안을 실무형 워크플로우 가이드로 개편한 문서입니다. 전체 협업 정책은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요.

## 1. 이슈 생성 및 브랜치 분기
- 모든 작업은 GitHub Issue 등록 후 `main` 최신 커밋에서 브랜치를 생성합니다.
- 브랜치명은 `feature/<member>-<topic>` 형식을 따릅니다.
- 작업 시작 전 수정 대상 파일이 다른 팀원 PR과 겹치는지 사전에 공유합니다.

## 2. 로컬 커밋 정돈 원칙
- 논리적 단위별로 커밋하고, 금지 커밋 메시지(`wip`, `update`, `fix` 단독)를 피합니다.
- Push 전 `git commit --amend`, `git reset --soft HEAD~1`, `git rebase -i`로 깔끔한 커밋 내역을 유지합니다.

## 3. PR 제출 및 코드 리뷰 절차
- 제출 전 `git fetch origin && git merge origin/main`으로 최신 `main`과의 충돌 여부를 먼저 점검합니다.
- `git log --oneline main..HEAD`로 커밋 히스토리를 점검하고, `python src/team_directory.py --check`를 실행합니다.
- PR 본문에 What / Why / How 및 `Closes #<이슈번호>`를 작성합니다.
- 리뷰어 최소 1명 Approve 및 코멘트 상호작용 완료 후 `main`에 병합합니다.

## 4. 통합 브랜치(develop) 사용 안내 (임시 제안)
- 모든 `feature/*` 브랜치는 `main` 대신 `develop` 브랜치로 먼저 병합한다.
