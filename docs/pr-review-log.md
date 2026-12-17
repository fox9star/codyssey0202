# PR & Code Review Simulation Log

> 본 문서는 로컬 Git 멀티 팀원 시뮬레이션에서 수행한 Issue #1~#10 및 PR #1~#10의 본문(What / Why / How / `Closes #N`)과 팀원 간 라인 근거 코드 리뷰·상호작용 기록을 정리합니다.
> 실제 GitHub 원격 저장소에 프로젝트를 올릴 때는 각 Issue/PR 템플릿 내용 그대로 GitHub Issue 및 PR을 생성해 URL을 연결하면 됩니다.

---

## 팀원별 최소 기준 충족 요약

| 팀원 | 생성/병합 PR (최소 2) | 작성한 리뷰 (타인 PR, 최소 2) | 리뷰 반영 경험 (최소 1) | 결과물(`team/`+`README`) 기여 | 트러블슈팅 참여 |
| --- | --- | --- | --- | --- | --- |
| 김민준 (`@minjun-kim`) | PR #1, #4, #7, #10 (4건) | PR #2, #5, #6 (3건) | PR #1, #4, #7 (3회) | `team/minjun.md`, `README.md` | `--amend`, `stash` |
| 이서연 (`@seoyeon-lee`) | PR #2, #5, #9 (3건) | PR #1, #3, #7, #8 (4건) | PR #2, #5, #9 (3회) | `team/seoyeon.md`, `README.md` | `reset --soft HEAD~1`, `stash` 검증 |
| 박도현 (`@dohyun-park`) | PR #3, #6, #8 (3건) | PR #1, #4, #9, #10 (4건) | PR #3, #6, #8 (3회) | `team/dohyun.md`, `README.md` | `revert`, `rebase -i` |

---

## PR 상세 기록

### PR #1 (`feature/minjun-contributing` -> `main`, Merge `625eead`)
- **작성자**: 김민준 | **연결 이슈**: `Closes #1`
- **What**: `docs/CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/task.md`, `.github/PULL_REQUEST_TEMPLATE.md` 추가
- **Why**: 팀 전체가 일관된 GitHub Flow 브랜치/커밋/PR 규칙을 따르기 위한 기반 마련
- **How**: 로컬 Markdown 링크 확인 및 `git commit --amend`로 누락된 템플릿 안내 메시지 보완(`a7f2c45`)
- **리뷰 상호작용**:
  - 이서연(`docs/CONTRIBUTING.md` L33-42): "커밋 컨벤션에 허용 타입만 있고 금지되는 의미 없는 메시지 구체 예시가 빠져 있습니다. `update`, `wip`, `bug fix` 같은 사례와 `main` 보호 규칙(1명 이상 Approve)을 명시하면 좋겠습니다."
  - 박도현(`docs/CONTRIBUTING.md` L45): "충돌 발생 시 누가 `git merge main`을 수행하고 어디에 기록하는지 책임 주체를 추가해 주세요."
  - 김민준 답변 & 반영(`8edb7c8`): 금지 커밋 기준, Branch Protection Rule, 코드 리뷰 규칙, 충돌 대응 흐름 섹션 추가 후 승인 획득.

### PR #2 (`feature/seoyeon-team-profile` -> `main`, Merge `e1dce64`)
- **작성자**: 이서연 | **연결 이슈**: `Closes #2`
- **What**: `team/seoyeon.md` 및 `docs/team-guidelines.md` 초안 추가
- **Why**: 팀원 소개 문서 작성 및 공통 작업 체크리스트 기반 마련
- **How**: `git reset --soft HEAD~1` 실습으로 잘못 스테이징된 임시 메모 파일을 제거한 뒤 깨끗하게 커밋(`d6eb13c`)
- **리뷰 상호작용**:
  - 김민준(`team/seoyeon.md` L3-6): "Git Author 외에 예상 GitHub 핸들과 담당 리뷰 영역(CODEOWNERS 연동 대비)을 함께 적어두면 좋겠습니다."
  - 이서연 답변 & 반영(`7381aa8`): `@seoyeon-lee` 핸들과 담당 리뷰 경로(`docs/`, `team/seoyeon.md`) 추가.

### PR #3 (`feature/dohyun-team-profile` -> `main`, Merge `9ce6830`)
- **작성자**: 박도현 | **연결 이슈**: `Closes #3`
- **What**: `team/dohyun.md` 추가 및 `README.md` 팀원 테이블 연결 (`git rebase -i`로 3개 커밋을 `12944fe` 하나로 정리)
- **Why**: 팀 소개 문서 완성 및 보너스 과제(`rebase -i`) 실습
- **How**: `git log --oneline main..HEAD`로 리베이스 전후 3개->1개 커밋 압축 검증
- **리뷰 상호작용**:
  - 이서연(`team/dohyun.md` L5 & `README.md` L23): "프로필 파일만 추가되고 `README.md` 팀 표의 `준비 중` 링크가 아직 그대로입니다. Python 타깃 버전(3.10+)과 함께 README 링크를 연결해 주세요."
  - 박도현 답변 & 반영(`f67f8ac`): Python 3.10+ 테스트 기준 추가 및 `README.md` 내 도현 행 링크 연결.

### PR #4 (`feature/minjun-team-intro` -> `main`, Merge `1fe64d1`)
- **작성자**: 김민준 | **연결 이슈**: `Closes #4`
- **What**: `team/minjun.md`, `src/team_directory.py` 검증 스크립트 추가, `README.md` 테이블 업데이트
- **Why**: 팀원 프로필 마크다운 파싱·검증을 자동화하고 민준 프로필 등록
- **How**: `git stash` / `git stash pop` 실습 후 `python src/team_directory.py --check` 실행 검증
- **리뷰 상호작용**:
  - 박도현(`src/team_directory.py` L43-45): "`team/` 폴더에 `README.md`가 추가되거나 필수 필드(`Git Author`, `역할`)가 비어 있어도 에러 없이 0을 반환합니다. `README.md` 제외 및 `--check` 실패 종료 코드 반환을 추가해 주세요."
  - 김민준 답변 & 반영(`4e1db7a`): `validate_profiles()` 및 `--check` CLI 옵션 구현 후 실행 통과 확인.

### PR #5 (`feature/seoyeon-readme-roadmap` -> `main`, Merge `e51ab76`)
- **작성자**: 이서연 | **연결 이슈**: `Closes #5`
- **What**: `README.md` 팀원 핸들·이서연 링크·`협업 워크플로우 요약` 섹션 추가 및 **비자명 충돌 #1** 해결(`413b302`)
- **Why**: PR #4와 동시에 `README.md` 같은 인접 라인(21~24행)을 수정하여 발생한 콘텐츠 충돌 해결 및 문서 통합
- **How**: `git merge main` 충돌 마커 제거 후 양쪽 변경 통합, 링크 및 섹션 구조 확인
- **리뷰 상호작용**:
  - 김민준(`README.md` L25-39): "충돌 해결 시 두 섹션이 잘 합쳐졌는데, `CONTRIBUTING.md` 바로가기 링크와 앞서 추가된 `--check` 옵션을 예시 명령에 맞춰 통일하면 좋겠습니다."
  - 이서연 답변 & 반영(`c92bab9`): `CONTRIBUTING.md` 링크 및 `python src/team_directory.py --check` 반영.

### PR #6 (`feature/dohyun-reorganize-guide` -> `main`, Merge `ccbfe6f`)
- **작성자**: 박도현 | **연결 이슈**: `Closes #6`
- **What**: `docs/team-guidelines.md`를 `docs/team-workflow-guide.md`로 개편(`06cc594`)
- **Why**: 초안 문서를 표준 협업 절차 문서로 승격 및 구조화
- **How**: 파일 이동 및 마크다운 문단 검증
- **리뷰 상호작용**:
  - 김민준(`docs/team-workflow-guide.md` L3): "문서 파일명이 바뀐 만큼 상단 안내 문구에서 상위 규칙 문서인 `CONTRIBUTING.md`를 직접 링크해 주세요."
  - 박도현 답변 & 반영(`f86b8f0`): `[CONTRIBUTING.md](CONTRIBUTING.md)` 상호 참조 링크 추가. (단, 이 PR에 포함된 임시 `develop` 제안 커밋 `b067afe`는 이후 PR #8에서 `git revert`로 안전 취소)

### PR #7 (`feature/minjun-guide-checklist` -> `main`, Merge `f791e29`)
- **작성자**: 김민준 | **연결 이슈**: `Closes #7`
- **What**: **비자명 충돌 #2(`CONFLICT (modify/delete)`)** 해결 및 체크리스트를 `docs/team-workflow-guide.md`로 이관(`9bb965c`)
- **Why**: PR #6에서 구 파일이 이동/개편된 사이 구 파일을 수정해 발생한 `modify/delete` 충돌 해결
- **How**: `git rm docs/team-guidelines.md`로 구 경로 정리 및 `docs/team-workflow-guide.md` 통합 확인
- **리뷰 상호작용**:
  - 이서연(`docs/team-workflow-guide.md` L14-16): "제출 전 `git log` 확인 전에 `git fetch origin && git merge origin/main`으로 최신 `main` 충돌 여부를 먼저 점검하는 단계를 넣는 게 안전합니다."
  - 김민준 답변 & 반영(`6cbb0d4`): PR 제출 전 `main` 동기화 점검 단계 추가.

### PR #8 (`fix/dohyun-revert-develop-rule` -> `main`, Merge `b6df052`)
- **작성자**: 박도현 | **연결 이슈**: `Closes #8`
- **What**: 원격 Push된 커밋 `b067afe`(`develop` 브랜치 안내)를 `git revert`로 취소(`7e446fc`)
- **Why**: GitHub Flow(`main` + `feature/*`) 원칙과 충돌하는 규칙을 공유 히스토리 재작성 없이 안전하게 제거
- **How**: `git revert --no-edit b067afe` 실행 및 `docs/team-workflow-guide.md` 내용 확인
- **리뷰 상호작용**:
  - 이서연(`docs/team-workflow-guide.md` L17-19): "`develop` 섹션은 깔끔히 제거되었습니다. 혼동 방지를 위해 `main` 단일 기준 브랜치 원칙을 한 줄 명시해 두면 재발을 막을 수 있겠습니다."
  - 박도현 답변 & 반영(`43900d7`): GitHub Flow 단일 `main` 병합 원칙 문장 보강.

### PR #9 (`feature/seoyeon-codeowners-and-logs` -> `main`, Merge `9cd1467`)
- **작성자**: 이서연 | **연결 이슈**: `Closes #9`
- **What**: `.github/CODEOWNERS`, `docs/conflict-resolution.md`, `docs/troubleshooting-log.md`, `docs/rebase-history.md` 추가
- **Why**: 협업 문서 3종 중 충돌/트러블슈팅 로그 완성 및 보너스 과제(`CODEOWNERS`, `rebase -i` 문서화) 완료
- **How**: 기록된 모든 커밋 해시 및 충돌 마커·명령 출력 대조 검증
- **리뷰 상호작용**:
  - 박도현(`.github/CODEOWNERS` L11-16): "현재 `/docs/` 전체가 이서연님 단독 지정되어 있는데, 충돌·트러블슈팅·워크플로우 문서는 공동 작성자(김민준/박도현)도 자동 리뷰어로 추가하는 편이 맞습니다."
  - 이서연 답변 & 반영(`6d910a0`): `/docs/conflict-resolution.md`, `/docs/troubleshooting-log.md`, `/docs/team-workflow-guide.md` 공동 오너 지정 반영.

### PR #10 (`docs/minjun-submission-index` -> `main`)
- **작성자**: 김민준 | **연결 이슈**: `Closes #10`
- **What**: `SUBMISSION.md`, `docs/pr-review-log.md`, `docs/study-notes.md`, `docs/git-log-evidence.txt` 추가
- **Why**: 제출물 인덱스 완성, PR/리뷰 전수 증빙 및 과제 목표 학습 노트 정리
- **How**: `python src/team_directory.py --check` 실행 및 `git log --oneline --graph --all` 검증
- **리뷰 상호작용**:
  - 박도현(`SUBMISSION.md`): "`SUBMISSION.md`에 `.github/CODEOWNERS`와 `docs/pr-review-log.md` 링크, 그리고 실제 GitHub 업로드 시 실행할 원격 연결 순서를 추가해 주세요."
  - 김민준 답변 & 반영: 링크 및 GitHub 연결 체크리스트 보완.
