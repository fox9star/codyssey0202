# Troubleshooting Log

> Git 협업 과정에서 자주 발생하는 실수 및 작업 전환 상황을 해결하기 위해 팀원 전원이 4가지 필수 시나리오(`--amend`, `reset --soft HEAD~1`, `revert`, `stash / stash pop`)를 직접 실행하고 재현 가능한 기록으로 남겼습니다.

---

## 시나리오 1: `git commit --amend` (최근 커밋 메시지 수정)

### 참여자
- 김민준 (시나리오 실행 및 기록), 이서연 (결과 검증)

### 상황
- `feature/minjun-contributing` 브랜치에서 `docs/CONTRIBUTING.md`와 `.github/` Issue/PR 템플릿 파일을 함께 커밋했으나, 커밋 메시지에 템플릿 추가 내역을 누락한 채 `docs: add contributing guide`(`f805288`)로 커밋했습니다.
- 아직 원격 저장소(`origin`)에 Push하기 전 로컬 상태였습니다.

### 시도한 명령/절차
```bash
git log -1 --oneline
# f805288 docs: add contributing guide

git commit --amend -m "docs: add contributing guide and Issue/PR templates"

git log -1 --oneline
# a7f2c45 docs: add contributing guide and Issue/PR templates
```

### 결과
- 기존 커밋 `f805288`이 새로운 커밋 해시 `a7f2c45`로 교체되며 커밋 메시지가 명확해졌습니다.
- **주의할 점**: `git commit --amend`는 기존 커밋을 수정하는 것이 아니라 **새 커밋 객체로 교체(히스토리 재작성)** 합니다. 이미 원격 저장소에 Push되어 팀원이 공유한 커밋에는 절대 사용하면 안 됩니다.

### 왜 이 방법을 선택했는가(Why)
- Push 전 로컬 전용 커밋이었고 파일 변경은 그대로 둔 채 커밋 메시지만 교정하면 되었기 때문에, 불필요한 추가 커밋을 만들지 않고 깔끔하게 정리할 수 있는 `--amend`를 선택했습니다.

---

## 시나리오 2: `git reset --soft HEAD~1` (로컬 커밋 취소 + 변경 유지)

### 참여자
- 이서연 (시나리오 실행 및 기록), 박도현 (결과 검증)

### 상황
- `feature/seoyeon-team-profile` 브랜치에서 `team/seoyeon.md`와 `docs/team-guidelines.md`를 커밋하면서 개인 임시 메모 파일(`docs/scratch-notes.txt`)까지 실수로 함께 스테이징하여 `ef585f5`로 커밋했습니다.
- 아직 Push하기 전이므로 작성한 파일 내용은 모두 보존하면서 커밋만 되돌려 불필요한 파일을 제외해야 했습니다.

### 시도한 명령/절차
```bash
git log -1 --oneline
# ef585f5 docs: add seoyeon profile and team workflow guidelines

git reset --soft HEAD~1
git status -s
# A  docs/scratch-notes.txt
# A  docs/team-guidelines.md
# A  team/seoyeon.md

git restore --staged docs/scratch-notes.txt
rm docs/scratch-notes.txt
git commit -m "docs: add Seoyeon Lee profile and initial team guidelines"

git log -1 --oneline
# d6eb13c docs: add Seoyeon Lee profile and initial team guidelines
```

### 결과
- `ef585f5` 커밋만 취소되고 3개 파일의 변경 내용은 모두 Staging 영역에 그대로 유지되었습니다.
- `docs/scratch-notes.txt`만 스테이징 해제 후 삭제하고 나머지 2개 파일만 깔끔하게 `d6eb13c`로 재커밋했습니다.
- **주의할 점**: `git reset --hard`를 쓰면 작업 내용까지 전부 삭제되므로 복구할 수 없습니다. 변경 사항을 유지하려면 반드시 `--soft`(스테이징 유지) 또는 `--mixed`(워킹 디렉터리 유지)를 사용해야 하며, 원격 공유 커밋에는 사용하면 안 됩니다.

### 왜 이 방법을 선택했는가(Why)
- 작성한 프로필과 가이드 파일은 모두 유효하므로 `--hard`로 지울 이유가 없었고, 스테이징 상태까지 그대로 살려 불필요한 파일 1개만 빠르게 빼고 재커밋하기 위해 `--soft`를 선택했습니다.

---

## 시나리오 3: `git revert` (원격에 Push된 커밋 취소)

### 참여자
- 박도현 (시나리오 실행 및 기록), 김민준 (코드 리뷰 및 검증)

### 상황
- PR #6(`feature/dohyun-reorganize-guide`) 작업 중 `docs/team-workflow-guide.md`에 GitHub Flow 원칙과 어긋나는 임시 섹션(`develop` 통합 브랜치 사용 안내)을 커밋 `b067afe`로 추가했고, 이 커밋이 `main`(`ccbfe6f`)에 병합되어 원격 `origin/main`까지 Push되었습니다.
- 이미 팀원들이 내려받아 공유된 `main` 히스토리를 훼손하지 않고 해당 변경만 안전하게 되돌려야 했습니다.

### 시도한 명령/절차
```bash
git checkout main
git pull origin main
git checkout -b fix/dohyun-revert-develop-rule

git revert --no-edit b067afe
# [fix/dohyun-revert-develop-rule 7e446fc] Revert "docs: add provisional develop branch note to workflow guide"
#  1 file changed, 3 deletions(-)

git push -u origin fix/dohyun-revert-develop-rule
# PR #8 생성 -> 리뷰 승인 후 main으로 병합 (b6df052)
```

### 결과
- 기존 커밋 `b067afe`를 삭제하거나 강제 푸시(`git push --force`)하지 않고, 해당 변경을 정반대로 되돌리는 새 커밋 `7e446fc`가 생성되어 PR #8(`b6df052`)로 안전하게 `main`에 반영되었습니다.
- **주의할 점**: `git revert`는 과거 커밋 이력을 남긴 채 상쇄 커밋을 추가하므로, 비밀번호/API 키 같은 민감 정보 유출 사고에는 이력 자체를 지우는 별도 조치(키 폐기 및 히스토리 정리)가 필요합니다.

### 왜 이 방법을 선택했는가(Why)
- 이미 원격 `origin/main`에 Push되어 다른 팀원의 브랜치(`feature/minjun-guide-checklist` 등)가 참조 중인 공유 이력이므로, `reset`이나 `rebase`로 히스토리를 재작성하면 팀원 전체에 심각한 충돌을 유발합니다. 협업 안전성을 위해 정식 취소 커밋을 남기는 `git revert`를 선택했습니다.

---

## 시나리오 4: `git stash` / `git stash pop` (작업 보관 후 전환)

### 참여자
- 김민준 (시나리오 실행 및 기록), 이서연 (상황 점검 및 검증)

### 상황
- `feature/minjun-team-intro` 브랜치에서 `README.md`의 팀 구성 표를 수정하던 중(커밋하기에는 미완성 상태), `main` 브랜치에 방금 병합된 PR #3의 변경 내역을 즉시 확인하기 위해 브랜치를 전환해야 했습니다.

### 시도한 명령/절차
```bash
git status -s
#  M README.md

git stash push -m "wip: update Minjun row and src section in README"
# Saved working directory and index state On feature/minjun-team-intro: wip: update Minjun row and src section in README

git status -s
# (워킹 트리 깨끗함)

git checkout main
git show --stat HEAD

git checkout feature/minjun-team-intro
git stash list
# stash@{0}: On feature/minjun-team-intro: wip: update Minjun row and src section in README

git stash pop
# Dropped refs/stash@{0} (...)
```

### 결과
- 미완성 변경 사항을 의미 없는 임시 커밋(`wip`)으로 남기지 않고 스택에 안전하게 보관한 뒤 `main`을 확인하고 돌아와 `git stash pop`으로 정확히 복원했습니다.
- **주의할 점**: `stash`는 로컬에만 저장되며 추적되지 않는 새 파일(Untracked file)까지 함께 보관하려면 `-u`(`--include-untracked`) 옵션이 필요합니다. 또한 복귀 시점에 파일이 크게 달라졌으면 `git stash pop` 과정에서 충돌이 날 수 있고, 충돌 시 stash 항목이 자동 삭제되지 않으므로 해결 후 `git stash drop`으로 정리해야 합니다.

### 왜 이 방법을 선택했는가(Why)
- 미완성 상태를 임시 커밋했다가 나중에 `reset`할 수도 있지만, 커밋 컨벤션상 `wip` 커밋 생성을 지양하고 브랜치 전환을 가장 빠르고 깔끔하게 처리하기 위해 `git stash`를 선택했습니다.
