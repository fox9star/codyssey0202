# History Cleanup Log (`git rebase -i`) — 보너스 과제

> 개인 feature 브랜치(`feature/dohyun-team-profile`, PR #3)에서 작업 중 생성된 잡다한 로컬 커밋들을 PR 생성 전에 `git rebase -i`로 정리(reword + squash)한 전/후 비교 기록입니다.

## 참여자
- 실행/작성: 박도현 (`@dohyun-park`)
- 리뷰/확인: 이서연 (`@seoyeon-lee`)

## 작업 시나리오
- `team/dohyun.md` 프로필 문서를 작성하면서 초안(`wip`), 목표 섹션 추가(`docs`), 핸들 및 리뷰 범위 보완(`fix`)을 각각 별도 커밋으로 남겼습니다.
- PR을 올리기 전, 의미 없는 `wip:` 커밋을 제거하고 논리적 하나의 단위 커밋으로 정리하기 위해 `git rebase -i main`을 실행했습니다.

## 정리 전(Before `git rebase -i`)
```bash
git log --oneline main..HEAD
```
```text
6d848b2 fix: add handle and review area in dohyun profile
a903e53 docs: add learning goals to dohyun profile
a7a2f12 wip: draft dohyun profile
```

## 수행한 `git rebase -i` 설정
```bash
git rebase -i main
```
편집기(todo list)에서 첫 커밋을 `reword`, 후속 두 커밋을 `squash`로 변경했습니다:
```text
reword a7a2f12 wip: draft dohyun profile
squash a903e53 docs: add learning goals to dohyun profile
squash 6d848b2 fix: add handle and review area in dohyun profile
```
통합 커밋 메시지:
```text
docs: add Dohyun Park team profile and learning goals
```

## 정리 후(After `git rebase -i`)
```bash
git log --oneline main..HEAD
```
```text
12944fe docs: add Dohyun Park team profile and learning goals
```

## 결과 및 주의사항
- 3개의 자잘한 커밋(`a7a2f12`, `a903e53`, `6d848b2`)이 PR 리뷰어가 한눈에 파악하기 쉬운 단일 커밋(`12944fe`)으로 정리되었고, 이후 PR #3(`9ce6830`)으로 병합되었습니다.
- **주의사항**: `git rebase -i`는 커밋 해시를 새로 생성하므로, **아직 Push하지 않았거나 본인만 사용하는 개인 feature 브랜치에서만** 실행해야 합니다. `main`이나 팀원이 함께 작업 중인 공유 브랜치에서는 절대 사용하지 않습니다.
