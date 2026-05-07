# Gilded Rose - 재고 관리 시스템 PRD

## 배경

Gilded Rose는 Allison이 운영하는 작은 여관으로, 최고급 상품만을 사고 팝니다. 상품은 판매 기한이 지날수록 품질이 점점 떨어지며, 이를 자동으로 관리하는 재고 갱신 시스템이 필요합니다.

## 아이템 속성

### SellIn
- 판매 가능한 기간이며, 하루에 1씩 줄어듭니다.

### Quality
- 상품의 가치입니다.
- 아이템 종류에 따라 시간이 지남에 따른 변화가 다릅니다.
  - 시간이 지날수록 가치가 줄어드는 아이템
  - 시간이 지날수록 가치가 올라가는 아이템
  - 시간이 지나도 가치가 유지되는 아이템

## 기본 규칙

- 하루가 끝나면 시스템은 모든 아이템의 SellIn과 Quality 값을 갱신합니다.
- 판매 기한이 지나면 Quality는 두 배 빠르게 떨어집니다.
- Quality는 절대 0 미만이 될 수 없습니다.
- Quality는 절대 50을 초과할 수 없습니다. (Sulfuras 제외)

## 아이템별 규칙

### 일반 아이템
- Quality 범위: 0 ~ 50
- 하루에 Quality 1씩 감소
- 남은 판매 기한(SellIn)이 음수가 되면 하루에 Quality 2씩 감소

### Aged Brie (숙성된 치즈)
- Quality 범위: 0 ~ 50
- 하루에 Quality 1씩 증가
- 남은 판매 기한(SellIn)이 음수가 되면 하루에 Quality 2씩 증가

### Backstage passes (콘서트 입장권)
- Quality 범위: 0 ~ 50
- 남은 판매 기한(SellIn)에 따라 Quality 변동:
  - SellIn > 10: 하루에 Quality 1씩 증가
  - SellIn 6 ~ 10: 하루에 Quality 2씩 증가
  - SellIn 1 ~ 5: 하루에 Quality 3씩 증가
  - SellIn이 음수가 되면 Quality는 무조건 0 (콘서트 종료)

### Sulfuras (전설의 아이템)
- 하루가 지나도 SellIn과 Quality 모두 변경되지 않음

### Conjured (마법 아이템)
- Quality 범위: 0 ~ 50
- 매일 Quality가 일반 아이템의 2배 속도로 감소
- **현재 구현 범위에서 제외**
