# Conflict Resolution Log

> Git 협업 실습 중 의도적으로 발생시킨 비자명 충돌 2건의 상황, 충돌 마커/Git 출력, 해결 절차 및 재발 방지 교훈을 기록합니다.

---

## 충돌 기록 #1 — 동일 파일 같은 hunk 수정 충돌 (`README.md`)

### 참여자
- 작성자: 이서연 (`@seoyeon-lee`, `feature/seoyeon-readme-roadmap` — PR #5)
- 상대: 김민준 (`@minjun-kim`, `feature/minjun-team-intro` — PR #4)

### 상황(What happened)
- 두 브랜치 모두 PR #3 병합 직후의 `main`(`9ce6830`)에서 분기했습니다.
- PR #4(`feature/minjun-team-intro`)가 먼저 `README.md`의 팀 구성 테이블(21~24행)에 김민준 프로필 링크와 역할 변경, 하단 `팀 디렉터리 검증 스크립트` 섹션을 추가하고 `main`(`1fe64d1`)으로 병합되었습니다.
- 같은 시점에 PR #5(`feature/seoyeon-readme-roadmap`)도 `README.md`의 동일한 인접 라인(21~24행)에서 팀원 GitHub 핸들 표기, 이서연 프로필 링크, `협업 워크플로우 요약` 섹션을 추가했기 때문에 `git merge main` 실행 시 비자명 콘텐츠 충돌이 발생했습니다.

### 충돌 내용(Conflict markers)
```text
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

```txt
<<<<<<< HEAD
| 김민준 | 팀 리드 / 워크플로우 설계 (`@minjun-kim`) | Minjun Kim | 프로필 등록 예정 |
| 이서연 | 협업 문서 / 코드 리뷰 & 트러블슈팅 (`@seoyeon-lee`) | Seoyeon Lee | [team/seoyeon.md](team/seoyeon.md) |
| 박도현 | 소스 유틸 / QA & 히스토리 관리 (`@dohyun-park`) | Dohyun Park | [team/dohyun.md](team/dohyun.md) |

## 협업 워크플로우 요약

1. Issue 생성 후 `feature/<member>-<topic>` 브랜치 분기
2. 커밋 컨벤션 준수 및 PR(`Closes #<이슈>`) 작성
3. 최소 1명 Approve + 실질 코멘트 반영 후 `main` 병합
=======
| 김민준 | 팀 리드 / GitHub Flow & Branch Protection | Minjun Kim | [team/minjun.md](team/minjun.md) |
| 이서연 | 협업 문서 / 리뷰 프로세스 | Seoyeon Lee | 준비 중 |
| 박도현 | 소스 유틸 / QA & 히스토리 관리 | Dohyun Park | [team/dohyun.md](team/dohyun.md) |
>>>>>>> main
```

### 해결 과정(How)
- **해결 전략**: `keep both + refactor` (PR #4의 `team/minjun.md` 링크·역할 업데이트·검증 스크립트 안내와 PR #5의 GitHub 핸들 표기·`team/seoyeon.md` 링크·`협업 워크플로우 요약` 섹션을 모두 통합)
- **수행한 명령/절차**:
  1. `git checkout feature/seoyeon-readme-roadmap`
  2. `git merge main` 실행 후 `git status -s`로 `UU README.md` 상태 확인
  3. `README.md`에서 `<<<<<<< HEAD`, `=======`, `>>>>>>> main` 마커를 제거하고 양쪽 최신 내용을 반영해 테이블과 섹션을 통합
  4. `git add README.md`
  5. `git commit -m "chore: resolve README.md team table merge conflict with main"`
  6. `git push`

### 결과(Outcome)
- 충돌 해결 커밋: `413b302` (`chore: resolve README.md team table merge conflict with main`)
- 리뷰 반영 후 최종 PR #5 병합 커밋: `e51ab76` (`Merge pull request #5 from feature/seoyeon-readme-roadmap`)
- `README.md`의 모든 팀원 프로필 링크와 안내 섹션이 누락 없이 통합되었습니다.

### 배운 점(Learnings)
- 여러 팀원이 동시에 `README.md` 같은 공용 인덱스 표를 수정할 경우 인접 라인 변경만으로도 충돌이 쉽게 발생합니다.
- 작업 시작 전 수정 섹션을 이슈에 명시해 분리하거나, 선행 PR 병합 즉시 `git merge main`으로 동기화하면 충돌 규모를 최소화할 수 있습니다.

---

## 충돌 기록 #2 — 파일 이동/이름 변경 vs 내용 수정 충돌 (`docs/team-guidelines.md`)

### 참여자
- 작성자: 김민준 (`@minjun-kim`, `feature/minjun-guide-checklist` — PR #7)
- 상대: 박도현 (`@dohyun-park`, `feature/dohyun-reorganize-guide` — PR #6)

### 상황(What happened)
- 두 브랜치 모두 PR #5 병합 직후의 `main`(`e51ab76`)에서 분기했습니다.
- PR #6(`feature/dohyun-reorganize-guide`)은 기존 `docs/team-guidelines.md`를 `docs/team-workflow-guide.md`로 이동(`git mv`)하고 전체 문단을 대폭 개편(유사도 50% 미만 변경으로 Git 상 delete + create로 기록)한 뒤 먼저 `main`(`ccbfe6f`)에 병합되었습니다.
- 같은 시점에 PR #7(`feature/minjun-guide-checklist`)은 기존 경로인 `docs/team-guidelines.md` 내부의 체크리스트를 확장 수정하고 있었기 때문에, `git merge main` 실행 시 파일 삭제/이동과 내용 수정이 충돌하는 비자명 `modify/delete` 충돌이 발생했습니다.

### 충돌 내용(Conflict markers / Git 출력)
```text
CONFLICT (modify/delete): docs/team-guidelines.md deleted in main and modified in HEAD.  Version HEAD of docs/team-guidelines.md left in tree.
Automatic merge failed; fix conflicts and then commit the result.
```

`git status -s` 출력:
```text
UD docs/team-guidelines.md
A  docs/team-workflow-guide.md
```

### 해결 과정(How)
- **해결 전략**: `migrate & clean up` (개편된 파일명 `docs/team-workflow-guide.md`를 유지하고, 구 파일 `docs/team-guidelines.md`에 추가한 사전 점검·`--check` 체크리스트 항목만 새 파일로 이관한 뒤 구 파일 삭제)
- **수행한 명령/절차**:
  1. `git checkout feature/minjun-guide-checklist`
  2. `git merge main` 실행 후 `UD docs/team-guidelines.md` 상태 확인
  3. `docs/team-guidelines.md`에 작성했던 체크리스트(사전 공유, 금지 커밋 안내, `--check` 실행 항목)를 `docs/team-workflow-guide.md` 각 섹션에 병합
  4. `git rm docs/team-guidelines.md`로 이전 파일 제거 확정
  5. `git add docs/team-workflow-guide.md`
  6. `git commit -m "chore: resolve modify/delete conflict by migrating checklist to team-workflow-guide"`
  7. `git push`

### 결과(Outcome)
- 충돌 해결 커밋: `9bb965c` (`chore: resolve modify/delete conflict by migrating checklist to team-workflow-guide`)
- 리뷰 반영 후 최종 PR #7 병합 커밋: `f791e29` (`Merge pull request #7 from feature/minjun-guide-checklist`)
- 구 파일(`docs/team-guidelines.md`) 잔존 없이 `docs/team-workflow-guide.md` 단일 문서로 깔끔하게 통합되었습니다.

### 배운 점(Learnings)
- 한 팀원이 파일 경로 변경이나 삭제를 진행하는 동안 다른 팀원이 구 경로 파일을 수정하면 내용 마커 대신 `modify/delete` 또는 `rename/delete` 충돌이 발생합니다.
- 파일명 변경·구조 개편 PR은 팀 채널에 먼저 공지하고 작은 단위로 빠르게 병합하는 것이 안전합니다.
