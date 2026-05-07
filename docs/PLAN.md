# Gilded Rose 리팩토링 계획

## 전략: 테스트 먼저, 작은 변경부터

리팩토링 전에 기존 동작을 보장하는 단위 테스트를 충분히 작성한다.
이후 영향 범위가 작은 변경부터 점차 큰 구조 변경 순서로 진행한다.

## 브랜치 전략

각 Phase는 독립된 브랜치에서 작업한다.

| Phase | 브랜치명 |
|-------|---------|
| Phase 1 | `phase/1-unit-tests` |
| Phase 2 | `phase/2-readability` |
| Phase 3 | `phase/3-extract-functions` |
| Phase 4 | `phase/4-class-separation` |

- 각 Phase 브랜치는 `main`에서 분기한다.
- Phase 완료 후 테스트가 모두 통과하면 `main`에 병합한다.

---

## Phase 1: 단위 테스트 작성

> 목표: 현재 동작을 모두 커버하는 테스트를 작성해 리팩토링 안전망 확보

`tests/test_gilded_rose.py`에 아래 케이스를 추가한다.

### 일반 아이템
- [ ] 하루 경과 시 quality 1 감소, sell_in 1 감소
- [ ] sell_in이 0 이하일 때 quality 2씩 감소 (두 배 속도)
- [ ] quality가 0 미만으로 내려가지 않음 (경계값)
- [ ] quality 상한 50 초과 불가

### Aged Brie
- [ ] 하루 경과 시 quality 1 증가
- [ ] sell_in이 0 이하일 때 quality 2씩 증가
- [ ] quality가 50을 초과하지 않음 (경계값)

### Backstage passes
- [ ] sell_in > 10: quality 1 증가
- [ ] sell_in 6~10: quality 2 증가
- [ ] sell_in 1~5: quality 3 증가
- [ ] sell_in < 0: quality = 0 (콘서트 종료)
- [ ] quality가 50을 초과하지 않음 (경계값)

### Sulfuras
- [ ] 하루 경과 후 sell_in 변화 없음
- [ ] 하루 경과 후 quality 변화 없음 (80 유지)

---

## Phase 2: 가독성 개선 (구조 변경 없음)

> 목표: 로직은 동일하게 유지하면서 코드 가독성만 향상

- [ ] 중첩 if-else를 조기 반환(early return) 또는 가드 절(guard clause)로 평탄화
- [ ] `item.quality = item.quality - item.quality` → `item.quality = 0` 으로 명확하게 변경
- [ ] 아이템 이름 문자열 상수로 추출 (`SULFURAS = "Sulfuras, Hand of Ragnaros"` 등)
- [ ] 각 변경 후 테스트 통과 확인

---

## Phase 3: 구조 분리 (중간 규모 변경)

> 목표: 아이템 타입별 로직을 별도 함수로 분리

- [ ] `update_quality()` 내부에서 아이템 타입 판별 후 전용 함수 호출
  - `_update_normal(item)`
  - `_update_aged_brie(item)`
  - `_update_backstage_passes(item)`
  - `_update_sulfuras(item)` (no-op)
- [ ] quality 범위 제한 로직을 공통 유틸 함수로 추출
  - `clamp_quality(item)` → quality를 0~50 범위로 제한
- [ ] 각 변경 후 테스트 통과 확인

---

## Phase 4: 클래스 분리 (큰 구조 변경)

> 목표: 각 아이템 타입을 독립 클래스로 분리하여 확장성 확보

- [ ] 아이템 업데이트 전략을 클래스로 분리
  - `NormalItem`
  - `AgedBrie`
  - `BackstagePasses`
  - `Sulfuras`
- [ ] `GildedRose.update_quality()`는 각 아이템 객체의 `update()` 호출만 담당
- [ ] `Item` 클래스는 건드리지 않음 (goblin의 요구사항)
- [ ] 각 변경 후 테스트 통과 확인

---

## 핵심 파일

| 파일 | 역할 |
|------|------|
| `gilded_rose.py` | 리팩토링 대상 (GildedRose, Item 클래스) |
| `tests/test_gilded_rose.py` | 단위 테스트 |
| `PRD.md` | 아이템별 규칙 명세 |

## 검증 방법

각 Phase 완료 시:
```
pytest tests/test_gilded_rose.py -v
```
모든 테스트가 통과해야 다음 Phase로 진행한다.
