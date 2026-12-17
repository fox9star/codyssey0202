# GitFlow Trio — 팀 협업 워크플로우 실습 저장소

> 3인 팀(김민준, 이서연, 박도현)이 **GitHub Flow**, **이슈-PR 연동**, **코드 리뷰**, **충돌 해결**, **Git 트러블슈팅**을 체득하기 위해 구성한 협업 실습 프로젝트입니다.

## 프로젝트 소개

- **GitHub 저장소**: <https://github.com/fox9star/codyssey0202>
- **실습 성격**: 로컬 Git 멀티 팀원 시뮬레이션 + 산출물 완성본 (`fox9star/codyssey0202`에 호스팅)
- **결과물 유형**: `(B) 팀 소개 문서 (README + team/)` + `src/` 팀 디렉터리 검증 스크립트
- **보너스 과제**: `git rebase -i` 히스토리 정리 + `.github/CODEOWNERS` 리뷰어 자동화 포함

## GitHub Flow 선택 이유

1. `main` 브랜치 하나만 항상 배포 가능한 상태로 유지하면 3~5인 소규모 팀에서 불필요한 브랜치 관리 비용을 줄일 수 있습니다.
2. 기능/문서 작업마다 `feature/*` 브랜치를 생성해 PR과 코드 리뷰를 거쳐 병합하므로 변경 추적과 품질 관리가 명확합니다.
3. 충돌 범위가 작고 피드백 주기가 빨라 협업 워크플로우 학습과 실무 적응에 가장 적합합니다.

## 팀 구성 및 역할

| 이름 | 역할 | Git Author | 소개 문서 |
| --- | --- | --- | --- |
| 김민준 | 팀 리드 / GitHub Flow & Branch Protection (`@minjun-kim`) | Minjun Kim | [team/minjun.md](team/minjun.md) |
| 이서연 | 협업 문서 / 코드 리뷰 & 트러블슈팅 (`@seoyeon-lee`) | Seoyeon Lee | [team/seoyeon.md](team/seoyeon.md) |
| 박도현 | 소스 유틸 / QA & 히스토리 관리 (`@dohyun-park`) | Dohyun Park | [team/dohyun.md](team/dohyun.md) |

## 협업 워크플로우 요약

자세한 규칙은 [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)를 참고합니다.

1. Issue 생성 후 `feature/<member>-<topic>` 브랜치 분기
2. 커밋 컨벤션 준수 및 PR(`Closes #<이슈>`) 작성
3. 최소 1명 Approve + 실질 코멘트 반영 후 `main` 병합

## 팀 디렉터리 검증 스크립트

```bash
python src/team_directory.py --check
```

## 저장소 구조

- `docs/`: 협업 가이드, 충돌 해결 기록, 트러블슈팅 로그, 리베이스 히스토리 비교
- `team/`: 팀원별 소개 마크다운 문서
- `src/`: 팀 소개 데이터 확인 및 검증용 Python 스크립트
- `SUBMISSION.md`: 팀원별 Issue/PR, 문서, Git 히스토리 증빙 인덱스
