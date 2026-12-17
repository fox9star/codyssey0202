# Submission Index

> **안내 (로컬 Git 시뮬레이션 기준)**: 본 저장소는 3인 가상 팀(`김민준`, `이서연`, `박도현`)으로 GitHub Flow·이슈/PR 기반 협업·비자명 충돌 2건·트러블슈팅 4종·보너스 과제(`git rebase -i`, `.github/CODEOWNERS`)를 **로컬 Git에서 실제 실행 및 검증**한 시뮬레이션 산출물입니다.
> 실제 GitHub 원격 저장소에 업로드할 때는 아래 `[실제 GitHub 저장소 생성 후 URL 입력]` 부분을 실제 저장소/Issue/PR URL로 교체하세요.

## Team
- **팀명**: GitFlow Trio (3인 시뮬레이션: 김민준, 이서연, 박도현)
- **선택 결과물**: `(B) 팀 소개 문서 (README + team/)` (+ `src/team_directory.py` 검증 스크립트)
- **저장소 URL**: <https://github.com/fox9star/codyssey0202>

## Member Issues & PRs (로컬 시뮬레이션 병합 기록 기준)

- **김민준 (`@minjun-kim`)**
  - Issue / PR #1 (`feature/minjun-contributing` -> Merge `625eead`, `Closes #1`): 협업 가이드 및 Issue/PR 템플릿 (`[GitHub PR #1 URL 입력]`)
  - Issue / PR #4 (`feature/minjun-team-intro` -> Merge `1fe64d1`, `Closes #4`): 민준 프로필 및 `src/team_directory.py` (`[GitHub PR #4 URL 입력]`)
  - Issue / PR #7 (`feature/minjun-guide-checklist` -> Merge `f791e29`, `Closes #7`): 비자명 충돌 #2(`modify/delete`) 해결 및 체크리스트 이관 (`[GitHub PR #7 URL 입력]`)
  - Issue / PR #10 (`docs/minjun-submission-index` -> `Closes #10`): `SUBMISSION.md`, PR/리뷰 로그, 학습 노트 및 히스토리 증빙 (`[GitHub PR #10 URL 입력]`)
  - 작성한 타인 코드 리뷰: PR #2, PR #5, PR #6

- **이서연 (`@seoyeon-lee`)**
  - Issue / PR #2 (`feature/seoyeon-team-profile` -> Merge `e1dce64`, `Closes #2`): 서연 프로필 및 가이드라인 초안 (`[GitHub PR #2 URL 입력]`)
  - Issue / PR #5 (`feature/seoyeon-readme-roadmap` -> Merge `e51ab76`, `Closes #5`): 비자명 충돌 #1(`README.md` 동일 hunk) 해결 및 워크플로우 요약 (`[GitHub PR #5 URL 입력]`)
  - Issue / PR #9 (`feature/seoyeon-codeowners-and-logs` -> Merge `9cd1467`, `Closes #9`): `.github/CODEOWNERS` 및 충돌·트러블슈팅·리베이스 로그 (`[GitHub PR #9 URL 입력]`)
  - 작성한 타인 코드 리뷰: PR #1, PR #3, PR #7, PR #8

- **박도현 (`@dohyun-park`)**
  - Issue / PR #3 (`feature/dohyun-team-profile` -> Merge `9ce6830`, `Closes #3`): `git rebase -i` 정리 후 도현 프로필 및 README 연결 (`[GitHub PR #3 URL 입력]`)
  - Issue / PR #6 (`feature/dohyun-reorganize-guide` -> Merge `ccbfe6f`, `Closes #6`): `team-guidelines.md` -> `team-workflow-guide.md` 개편 (`[GitHub PR #6 URL 입력]`)
  - Issue / PR #8 (`fix/dohyun-revert-develop-rule` -> Merge `b6df052`, `Closes #8`): 원격 Push 커밋 `b067afe`에 대한 `git revert` 실행 (`[GitHub PR #8 URL 입력]`)
  - 작성한 타인 코드 리뷰: PR #1, PR #4, PR #9, PR #10

## Key Docs & Deliverables
- Contributing: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)
- Conflict log: [docs/conflict-resolution.md](docs/conflict-resolution.md)
- Troubleshooting log: [docs/troubleshooting-log.md](docs/troubleshooting-log.md)
- Workflow guide & PR/Review log: [docs/team-workflow-guide.md](docs/team-workflow-guide.md), [docs/pr-review-log.md](docs/pr-review-log.md)
- Team Intro (`README + team/`): [README.md](README.md), [team/minjun.md](team/minjun.md), [team/seoyeon.md](team/seoyeon.md), [team/dohyun.md](team/dohyun.md)
- Python Validator (`src/`): [src/team_directory.py](src/team_directory.py)
- Study Notes (6대 과제 목표): [docs/study-notes.md](docs/study-notes.md)

## Bonus Tasks
- History Cleanup (`git rebase -i`): [docs/rebase-history.md](docs/rebase-history.md)
- Codeowners Automation: [.github/CODEOWNERS](.github/CODEOWNERS)

## Evidence
- `git log --oneline --graph --all` 텍스트 증빙: [docs/git-log-evidence.txt](docs/git-log-evidence.txt) (PR #1~#10 병합 기준 수록; 최신 전체 그래프는 `git log --oneline --graph --all`로 확인)

## GitHub 원격 저장소 연결 및 남은 웹 설정 체크리스트
1. 원격 연결 및 `main` 브랜치 Push 완료 대상: <https://github.com/fox9star/codyssey0202>
   ```bash
   git remote add origin https://github.com/fox9star/codyssey0202.git
   git push -u origin main
   ```
2. GitHub 웹 UI(`Settings -> Collaborators`)에서 팀원 3~5명 초대 및 실제 팀원 GitHub 핸들로 `.github/CODEOWNERS`·`team/*.md` 교체
3. `Settings -> Branches -> Branch protection rules`에서 `main` 보호 규칙 설정:
   - Require a pull request before merging (최소 1명 Approve)
   - `main` 직접 Push 금지 (Do not allow bypassing the above settings 권장)
4. 실제 GitHub 상에서 Issue/PR을 추가 생성한 경우 위 `Member Issues & PRs`의 `[GitHub PR #... URL 입력]` 항목에 웹 URL 반영
