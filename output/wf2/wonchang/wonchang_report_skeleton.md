# [그레이트 원창 물류센터] 물리적 리스크 분석 보고서

> 분석 모드: 정규 · 기준일: 미입력(실행일 기준) · 보유기간: 미입력(exit 평가 생략)
> 룰셋: ruleset-untagged@7fb5838 · 임계값 검증: 참조 21건 중 verified 21건 · 벤치마크: 미적용 · 입지 조회: 미조회
> 한계: 본 보고서는 IM과 도면 기반의 스크리닝 결과이며 PCA·현장 실사를 대체하지 않는다. ⚪ 판정 보류 항목은 '정상'이 아니라 입력이 확인되지 않아 평가하지 않은 항목이다.

## 0. 요약 대시보드

| 🔴 | 🟡 | 🟢 | ⚪ 판정 보류 | 미발동 |
|---|---|---|---|---|
| 5 | 0 | 10 | 20 | 2 |

- 등급 정책: 단일 등급 — 🔴·🟡 구분 없이 발동은 모두 🔴 (severity_policy.yaml)
- 검증 입력 기준: 🔴 3 · 🟡 0 · 🟢 10 · ⚪ 7 / †IM 기준(주장값 포함): 🔴 2 · 🟡 0 · ⚪ 13
- 보유 중 심각도 상승 예정: 0건
- IM–도면 불일치: 10건 (IM 과장 0 · IM 보수 2 · 방향 없음 8)
- 스펙 확정 현황: 확정(교차) 45 · 주장값 4 · 확정 74
- 📐벡터 측정값 사용 판정: 2건 — 🟢 SP10(main), 🟢 SP14(main) (도면에 치수로 적힌 값이 아니라 벡터 PDF 좌표로 잰 값을 입력으로 씀)

**우선 확인 Top 3** (정렬: 심각도 → V01 연관 → 상관관계 연결 수 → 카테고리 우선순위)

1. 🔴 **FR04** 저온동 단열재 화재 [main] — <!-- LLM:top3_1 -->
2. 🔴 **CL04** 온도대 전환 유연성 [main] — <!-- LLM:top3_2 -->
3. 🔴 **SP02** 유효층고 미달 [main] — <!-- LLM:top3_3 -->

<!-- LLM:summary -->

## 1. 자산 프로파일

### 주건축물 (물류센터) [main]

| 항목 | 값 | 상태 | 출처 |
|---|---|---|---|
| 기둥 스팬(장변) | 11.0m | 확정(교차) | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 96, sheet_no A-302 [근거](output/wf2/wonchang/crops/building_main_x_column_span_x_m_0.png) |
| 지상층수 | 10층 | 확정(교차) | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 6, sheet_no A-101 [근거](output/wf2/wonchang/crops/building_main_x_floors_above_0.png) |
| 지하층수 | 1층 | 확정(교차) | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 6, sheet_no A-101 [근거](output/wf2/wonchang/crops/building_main_x_floors_below_0.png) |
| 연면적 | 111,934.06㎡ | 확정(교차) | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 6, sheet_no A-101 [근거](output/wf2/wonchang/crops/building_main_x_gross_floor_area_m2_0.png) |
| 저온·냉동 면적 | 37,894.213㎡ | 주장값 | [NHIS] 그레이트 원창 물류센터 매입 담보대출_ · page 14, table 1 |
| 저온동 단열재 종류 | 우레탄 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 49, sheet_no A-185 [근거](output/wf2/wonchang/crops/building_main_x_cold_insulation_material_0.png) |
| 저온·냉동 면적 비율(기재값) | 100.0% | 주장값 | [NHIS] 그레이트 원창 물류센터 매입 담보대출_ · page 6, table 1 |
| 기둥 스팬(단변) | 11.0m | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 96, sheet_no A-302 [근거](output/wf2/wonchang/crops/building_main_x_column_span_y_m_0.png) |
| 도크 수 | 192 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 22, sheet_no A-131 [근거](output/wf2/wonchang/crops/building_main_x_dock_count_0.png) |
| 도크레벨러 수 | 16 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 188, sheet_no A-731 [근거](output/wf2/wonchang/crops/building_main_x_dock_leveler_count_0.png) |
| 방화구획 최대 면적 | 1,925.27㎡ | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 31, sheet_no A-154 [근거](output/wf2/wonchang/crops/building_main_x_fire_compartment_max_m2_0.png) |
| 화물용 승강기 대수 | 0 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 26, sheet_no A-141 [근거](output/wf2/wonchang/crops/building_main_x_freight_elevator_count_0.png) |
| 램프 형상 | 나선형 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 23, sheet_no A-132 [근거](output/wf2/wonchang/crops/building_main_x_ramp_form_0.png) |
| 오픈(지붕 없는) 램프 구간 | 있음 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 112, sheet_no A-334 [근거](output/wf2/wonchang/crops/building_main_x_ramp_open_section_0.png) |
| 오픈 램프 스노우멜팅(로드히팅·열선) 설비 | 있음 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 24, sheet_no A-133 [근거](output/wf2/wonchang/crops/building_main_x_ramp_snow_melting_0.png) |
| 램프 폭 | 14.0m | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 13, sheet_no A-108 [근거](output/wf2/wonchang/crops/building_main_x_ramp_width_m_0.png) |
| 스프링클러 형식 | 준비작동식 | 주장값 | [NHIS] 그레이트 원창 물류센터 매입 담보대출_ · page 36 |
| 구조형식 | 복합 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 6, sheet_no A-101 [근거](output/wf2/wonchang/crops/building_main_x_structure_type_0.png) |
| 지형 단차 진입도로로 여러 층 직접 접안 | 없음 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 10, sheet_no A-105 [근거](output/wf2/wonchang/crops/building_main_x_terrain_multi_level_access_0.png) |
| 화물차 동선 최소 통과 높이 | 4.9m | 확정 📐벡터 측정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 176, sheet_no A-606 [근거](output/wf2/wonchang/crops/vector_truck_clearance_1F_dock_A606.png) |
| 준공연도(사용승인) | 2023 | 주장값 | [NHIS] 그레이트 원창 물류센터 매입 담보대출_ · page 42, table 1 |
| 램프 통행 방향 | 양방향 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 23, sheet_no A-132 [근거](output/wf2/wonchang/crops/building_main_x_ramp_type_1.png) |
| 대형차 최소 회전반경(램프·하역장 동선) | 12.5m | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 13, sheet_no A-108 [근거](output/wf2/wonchang/crops/building_main_x_turning_radius_m_0.png) |
| 외벽 패널 심재 | 글라스울 | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 206, sheet_no A-901 [근거](output/wf2/wonchang/crops/building_main_x_wall_panel_core_0.png) |
| 창고 내부 깊이(하역장 측 벽~반대편 벽) | 53.6m | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 115, sheet_no A-403 [근거](output/wf2/wonchang/crops/building_main_x_warehouse_depth_m_1.png) |
| 저온동 단열재 두께 | 250.0mm | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 49, sheet_no A-185 [근거](output/wf2/wonchang/crops/building_main_x_cold_insulation_thickness_mm_0.png) |

| 층 | 용도 | 면적 | 설계하중 | 유효층고 | 직접접안 |
|---|---|---|---|---|---|
| B1 | 기계 | 1,377.11㎡ | — | — | — |
| 1F | 창고 | 13,343.91㎡ | — | ≤8.55m (보 하단) | 있음 |
| 2F | 사무 | 2,036.97㎡ | — | — | — |
| 3F | 창고 | 13,316.91㎡ | — | ≤8.55m (보 하단) | 있음 |
| 4F | 창고 | 13,316.91㎡ | — | ≤8.55m (보 하단) | 있음 |
| 5F | 창고 | 13,316.91㎡ | — | ≤8.55m (보 하단) | 있음 |
| 6F | 창고 | 13,316.91㎡ | — | ≤8.55m (보 하단) | 있음 |
| 7F | 창고 | 13,316.91㎡ | — | ≤8.55m (보 하단) | 있음 |
| 8F | 창고 | 13,316.91㎡ | — | ≤8.55m (보 하단) | 있음 |
| 9F | 창고 | 13,316.91㎡ | — | ≤8.35m (보 하단) | 있음 |
| 10F | 사무 | 1,982.88㎡ | — | — | — |

**하역장·야드** (하역장 하부 = 위층 야드 데크 아래 구역. 층 대표 유효층고는 일반 구역 값. 램프 접합·하부 = 건물 램프가 이 층 창고 위·옆에 붙은 구역)

| 층 | 접안 구획 폭×깊이 | 야드 깊이 | 하역장 하부 층고 / 유효층고 | 하역장 하부 면적 (층 면적 대비) | 램프 접합·하부 (면적) |
|---|---|---|---|---|---|
| 1F | 3.1m × 11.0m | 25.65m 📐벡터 측정 | — / — | — | — |
| 3F | 3.1m × 11.0m | 25.6m 📐벡터 측정 | — / — | — | — |
| 4F | 3.1m × 11.0m | 25.7m 📐벡터 측정 | — / — | — | — |
| 5F | 3.1m × 11.0m | 25.7m 📐벡터 측정 | — / — | — | — |
| 6F | 3.1m × 11.0m | 25.81m 📐벡터 측정 | — / — | — | — |
| 7F | 3.1m × 11.0m | 25.81m 📐벡터 측정 | — / — | — | — |
| 8F | 3.1m × 11.0m | 25.81m 📐벡터 측정 | — / — | — | — |
| 9F | 3.1m × 11.0m | 25.81m 📐벡터 측정 | 10.0m / ≤8.35m (보 하단) | 3,619.1㎡ 📐벡터 측정 (27.2%) | — |

### 부속건축물 (경비동) [guard]

| 항목 | 값 | 상태 | 출처 |
|---|---|---|---|
| 연면적 | 25.18㎡ | 확정(교차) | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 6, sheet_no A-101 [근거](output/wf2/wonchang/crops/building_guard_x_gross_floor_area_m2_0.png) |

### 단지 공용

| 항목 | 값 | 상태 | 출처 |
|---|---|---|---|
| 대지면적 | 27,351.5㎡ | 확정(교차) | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 6, sheet_no A-101 [근거](output/wf2/wonchang/crops/asset_x_x_site_area_m2_0.png) |
| 단지 진입로 차도 폭(최소) | 4.0m | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 13, sheet_no A-108 [근거](output/wf2/wonchang/crops/asset_x_x_access_road_width_m_0.png) |
| 트럭야드 깊이 | 13.0m | 확정 | 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 178, sheet_no A-702 [근거](output/wf2/wonchang/crops/asset_x_x_truck_yard_depth_m_0.png) |

## 2. 스펙 경쟁력 — 벤치마크 포지셔닝

벤치마크 미적용 — WF1 벤치마크 DB가 아직 없다(구현 3단계).

## 3. IM–도면 정합성

| 항목 | IM 기재 | 도면 | 확정값 | 방향 |
|---|---|---|---|---|
| 저온동 단열재 두께 (main) | — | 250.0mm, 200.0mm, 100.0mm | 250.0mm (확정) | — |
| 램프 통행 방향 (main) | 단방향 | 양방향 | 양방향 (확정) | IM 보수 |
| 대형차 최소 회전반경(램프·하역장 동선) (main) | — | 12.5m, 12.0m | 12.5m (확정) | — |
| 외벽 패널 심재 (main) | 글라스울, 글라스울 | 글라스울, 우레탄 | 글라스울 (확정) | — |
| 창고 내부 깊이(하역장 측 벽~반대편 벽) (main) | 53.0m | 42.6m | 53.6m (확정) | IM 보수 |
| 층 온도대 (main 1F) | 저온, 상온 | 저온 | 저온 (확정) | 방향 없음 |
| 층 온도대 (main 3F) | 저온, 상온 | 저온 | 저온 (확정) | 방향 없음 |
| 층 온도대 (main 4F) | 저온, 상온 | 저온 | 저온 (확정) | 방향 없음 |
| 층 온도대 (main 5F) | 저온, 상온 | 저온 | 저온 (확정) | 방향 없음 |
| 층 온도대 (main 6F) | 저온, 상온 | 저온 | 저온 (확정) | 방향 없음 |
| 층 온도대 (main 7F) | 저온, 상온 | 저온 | 저온 (확정) | 방향 없음 |
| 층 온도대 (main 8F) | 저온, 상온 | 저온 | 저온 (확정) | 방향 없음 |
| 유효층고(천정·보·배관 하단) (main 9F) | — | 8.35m, 8.87m, 8.55m | 8.35m (확정) | — |
| 층 온도대 (main 9F) | 저온, 상온 | 저온 | 저온 (확정) | 방향 없음 |

<!-- LLM:consistency -->

## 4. 입지 리스크

입지 조회 미실행 — 입지 룰(LC)은 구현 2단계에서 추가된다.

## 5. 리스크 평가 결과

### 🔴 CL04. 온도대 전환 유연성 [main] †IM 기준

- **판정 입력:** has_cold=있음, refrigerant=—
- **추론 근거:** <!-- LLM:basis:CL04@main -->
- **근본 원인:** <!-- LLM:root:CL04@main -->
- **연쇄 리스크:** <!-- LLM:cascade:CL04@main -->
- **DD 확인 포인트:** <!-- LLM:dd:CL04@main -->

### 🔴 FR04. 저온동 단열재 화재 [main] †IM 기준

- **판정 입력:** cold_insulation_combustibility=난연, cold_ratio=1.0, has_cold=있음
- **추론 근거:** <!-- LLM:basis:FR04@main -->
- **근본 원인:** <!-- LLM:root:FR04@main -->
- **연쇄 리스크:** <!-- LLM:cascade:FR04@main -->
- **DD 확인 포인트:** <!-- LLM:dd:FR04@main -->

### 🔴 SP02. 유효층고 미달 [main]

- **판정 입력:** warehouse_floors.clear_height_m=[9F ≤8.35 (보 하단); 1F ≤8.55 (보 하단); 3F ≤8.55 (보 하단); 4F ≤8.55 (보 하단); 5F ≤8.55 (보 하단); 6F ≤8.55 (보 하단); 7F ≤8.55 (보 하단); 8F ≤8.55 (보 하단)]
- **적용 임계값:** clear_height.yellow=8.5 (default, 검증)
- **추론 근거:** <!-- LLM:basis:SP02@main -->
- **근본 원인:** <!-- LLM:root:SP02@main -->
- **연쇄 리스크:** <!-- LLM:cascade:SP02@main -->
- **DD 확인 포인트:** <!-- LLM:dd:SP02@main -->

### 🔴 SP13. 단지 진입로 제약

- **판정 입력:** access_road_width_m=4.0
- **적용 임계값:** access_road_width.red=8 (default, 검증)
- **추론 근거:** <!-- LLM:basis:SP13@None -->
- **근본 원인:** <!-- LLM:root:SP13@None -->
- **연쇄 리스크:** <!-- LLM:cascade:SP13@None -->
- **DD 확인 포인트:** <!-- LLM:dd:SP13@None -->

### 🔴 V01. IM–도면 스펙 불일치

- **판정 입력:** v01.discrepancy_count=10, v01.overstated_count=1, v01.overstated_sensitive_count=0
- **추론 근거:** <!-- LLM:basis:V01@None -->
- **근본 원인:** <!-- LLM:root:V01@None -->
- **연쇄 리스크:** <!-- LLM:cascade:V01@None -->
- **DD 확인 포인트:** <!-- LLM:dd:V01@None -->

### 🟢 FR02. 방화구획 대면적 [main]

- **판정 입력:** fire_compartment_max_m2=1,925.27
- **적용 임계값:** fire_compartment_area.yellow=3000 (default, 검증)
- **추론 근거:** <!-- LLM:basis:FR02@main -->

### 🟢 FR05. 창고 내부 깊이 과대 (소방대 진입 거리) [main]

- **판정 입력:** warehouse_depth_m=53.6
- **적용 임계값:** warehouse_depth.red=77 (default, 검증)
- **추론 근거:** <!-- LLM:basis:FR05@main -->

### 🟢 SP03. 기둥 스팬·랙 효율 [main]

- **판정 입력:** column_span_x_m=11.0, column_span_y_m=11.0
- **적용 임계값:** column_span.yellow=11.0 (default, 검증)
- **추론 근거:** <!-- LLM:basis:SP03@main -->

### 🟢 SP04. 도크 부족 [main]

- **판정 입력:** dock_density=56.7
- **적용 임계값:** dock_density.red=50 (default, 검증)
- **추론 근거:** <!-- LLM:basis:SP04@main -->

### 🟢 SP06. 트럭야드 협소 [main]

- **판정 입력:** truck_yard_depth_m=13.0
- **적용 임계값:** truck_yard_depth.red=13 (default, 검증)
- **추론 근거:** <!-- LLM:basis:SP06@main -->

### 🟢 SP07. 수직반송 의존 [main]

- **판정 입력:** handling_type=다층 램프형
- **추론 근거:** <!-- LLM:basis:SP07@main -->

### 🟢 SP08. 대형차 회전반경 부족 [main]

- **판정 입력:** turning_radius_m=12.5
- **적용 임계값:** turning_radius.red=12.0 (default, 검증)
- **추론 근거:** <!-- LLM:basis:SP08@main -->

### 🟢 SP10. 창고 상부 데크 야드·램프 (하부·접합부 누수) [main] 📐벡터 측정

- **📐벡터 측정 입력:** 하역장 하부 면적(위층 야드 데크 아래 구역) (main 9F) = 3,619.1㎡ — 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 105, sheet_no A-311 [근거](output/wf2/wonchang/crops/vector_under_yard_9F_part1_Y5_to_garden.png) (도면에 치수로 적힌 값이 아니라 벡터 PDF 좌표로 잰 값)
- **판정 입력:** floors_with_under_ramp=[], floors_with_under_yard=[9F]
- **추론 근거:** <!-- LLM:basis:SP10@main -->
- **DD 확인 포인트:**
  - 10F 옥상주차장 방수층·보호층 상태와 신축이음·트렌치·루프드레인 위치, 바로 아래 9F 천정(우레탄 뿜칠) 젖음·누수 흔적
  - 데크 설계 차량하중(구조도면 없음)과 포장 균열·처짐, 제설제 사용 이력
  - 9F 하부 구역 유효고 실측과 랙 배치(보 하단 8.35는 배관 미반영 상한)
  - 하부 구역 면적 3,619.1㎡는 벡터 좌표 측정값 — 도면 표기 치수 또는 현장 실측으로 확인
  - 램프-본동 X5~X6 E.J 이격부 지수(止水) 처리와 주변 누수 흔적
  - 준공 후 누수 하자 처리 이력과 같은 부위 재발 여부, 컨버전 공사 범위에 옥상 방수 점검·보수가 들어 있는지

### 🟢 SP12. 오픈 램프 결빙 방지 설비 부재 [main]

- **판정 입력:** floors_above=10, ramp_open_section=있음, ramp_slope_pct=—, ramp_snow_melting=있음, ramp_type=양방향, terrain_multi_level_access=없음
- **추론 근거:** <!-- LLM:basis:SP12@main -->
- **DD 확인 포인트:**
  - 스노우멜팅 준공 시공 여부와 실제 설치 범위(A-133 별 해치 구간 = 9F→10F 회전 전체) 현장 확인 — 설계 단계 표기만 있음
  - 전기도면(간선·분전반 계통도·단선결선도)으로 설계 용량(kW)·판넬·전용 변압기 여부와 동시 가동 부하율 확인
  - 온도·강설 센서 자동 제어 동작, 수동 상시 통전 여부, 방재실 연동·고장 경보
  - 램프 트렌치·드레인 동결과 녹은 물의 재결빙, 하부 층 측면 개방부 눈 들이침
  - 10F 옥상주차장 스노우멜팅 비설치 구간의 제설 계획과 제설제 사용(SP10 방수층 영향)
  - 겨울철 램프 통제·미끄럼 사고 이력

### 🟢 SP14. 화물차 동선 통과 높이 부족 [main] 📐벡터 측정

- **📐벡터 측정 입력:** 화물차 동선 최소 통과 높이 (main) = 4.9m — 건축도면 - 인천 서구 그레이트 원창 물류센터_20 · page 176, sheet_no A-606 [근거](output/wf2/wonchang/crops/vector_truck_clearance_1F_dock_A606.png) (도면에 치수로 적힌 값이 아니라 벡터 PDF 좌표로 잰 값)
- **판정 입력:** truck_route_clearance_m=4.9
- **적용 임계값:** truck_route_clearance.red=3.9 (default, 검증)
- **추론 근거:** <!-- LLM:basis:SP14@main -->
- **DD 확인 포인트:**
  - 1F 화물주차장 접안 위치의 보·배관·조명·스프링클러 하단 실측 — 4.9는 보 하단까지의 벡터 측정값으로 설비 하단 미반영
  - 1F 차로 진입부 '상부 미세먼지 저감장치' 하단 높이 실측
  - 1F 차로(Y7~Y8) 위 3F 차로 슬래브 하부 높이와 램프 회전 구간 종단 곡선부 여유
  - 1F 접안 위치에서 윙바디 윙 개폐 가능 여부와 임차인 운영 차종(윙바디·냉동탑차·컨테이너 섀시)
  - 높이 제한 표지·높이제한바 위치와 표기 높이, 보 하부 충돌 흔적

### ⚪ CL01. 냉동설비·냉매 리스크 [main] †IM 기준

- **판정 보류 사유:** 입력 미확인 — 미확인 입력: 냉매 종류 (main)
- **판정 입력:** building_age=3, has_cold=있음, refrigerant=—
- **적용 임계값:** cold_refrigeration_age.red=15 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 냉동기 형식·냉매 종류와 고압가스 허가·검사 이력 — 기계 준공도면 확보; 냉동설비 소유(임대인/임차인)와 철거·원상복구 책임; 냉매 회수·폐기 계획과 고압가스 변경 인허가가 컨버전 일정에 반영됐는지; 도면 표제란 '북항물류센터 신축공사' — 같은 이름의 실사 사례(golden bukhang)가 있으면 냉동설비 기재 대조

### ⚪ CL02. 바닥 동상 [main] †IM 기준

- **판정 보류 사유:** 입력 미확인 — 미확인 입력: 저온동 바닥 동상 방지 설비 (main)
- **판정 입력:** cold_floor_heave_protection=—, has_cold=있음
- **DD 확인 포인트:** 미확인 입력 확보; 1F 바닥 동상 방지 설비(히팅 코일·통기관) 유무 — 기계도면·현장 확인; 1F 바닥 레벨 측정과 균열·들뜸 흔적; 컨버전 견적에 1F 바닥 보수가 포함됐는지

### ⚪ CL03. 단열 패널 열화·결로 [main] †IM 기준

- **판정 보류 사유:** 임계값 미정 — 미확인 입력: thresholds.yaml: CL03 red/yellow
- **판정 입력:** building_age=3, has_cold=있음
- **DD 확인 포인트:** 미확인 입력 확보; 단열 패널·뿜칠 결로·결빙 흔적과 도어·도크씰 기밀 상태; 1차·2차 전환 사이 저온층과 상온층이 맞닿는 층(예: 4F/5F, 7F/8F)의 천정·바닥 열교 대책이 견적에 있는지(conversion_cases.yaml 석남 SNK 사례)

### ⚪ FR01. 패널 심재 가연성 [main]

- **판정 보류 사유:** 입력 미확인 — 미확인 입력: 지붕 패널 심재 (main)
- **판정 입력:** panel_combustibility=불연, roof_panel_combustibility=—
- **DD 확인 포인트:** 미확인 입력 확보; 지붕 구조가 RC 슬래브로 전 구간 동일한지(패널 지붕 구간 유무) 확인 — 확인되면 roof_panel_core 비해당 처리; 외벽 글라스울 패널 시험성적서·납품서; 작업장·도크 벽체 PIR 패널 등 내부 패널 심재와 컨버전 후 재구획 패널 사양

### ⚪ FR03. 스프링클러 형식 부적합 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** sprinkler_type=준비작동식, warehouse_floors.clear_height_m.max=8.55
- **적용 임계값:** sprinkler_esfr_clear_height.red=13.7 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 소방 준공도면(헤드 형식·설치 높이·수원·펌프); 컨버전 소방설계와 임차인 랙·메자닌 계획 대비 인랙 헤드 추가 계획; IM의 In-Rack 분기배관·밸브 선반영 주장(claim:11·14) 현장 확인

### ⚪ FR06. 오버헤드도어 하부 살수장애 [main]

- **판정 보류 사유:** 입력 미확인 — 미확인 입력: 오버헤드도어 하부 스프링클러 살수장애(헤드 미설치) (main)
- **판정 입력:** ohd_sprinkler_gap=—
- **DD 확인 포인트:** 미확인 입력 확보; 소방 평면도의 OHD 하부(문 안쪽) 헤드 유무와 개방 시 간섭; 컨버전 OHD 교체 설계에 하부 헤드(측벽형·드라이펜던트) 반영 여부; 현 저온 운영 중 출입문·유니트쿨러 주변 미경계구역

### ⚪ G01. 배관 노후 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** building_age=3
- **적용 임계값:** aging_piping.red=30 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 건축물대장 사용승인일로 준공연도 확정(IM 주장값 2023 대체) — 확정 시 G01~G10 재판정; 기계(배관) 준공도면 확보 — 본 도면 세트에 기계도면 없음; 하자보수 보증 잔여기간과 준공 후 누수·배관 하자 처리 내역; 보유기간(holding_years) 입력 — 보유기간 말 판정용

### ⚪ G02. 수변전설비 노후 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** building_age=3
- **적용 임계값:** aging_substation.red=20 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 단선결선도·수전 용량과 최대수요전력 실적; 컨버전 후 저온 전용 변압기 휴지·한전 계약전력 변경 계획(conversion_cases.yaml 상봉리 사례 — 실사 기재); 변압기 제조연도·절연유 분석; 사용승인일 확인 후 연식 재판정

### ⚪ G03. 화물용 승강기·수직반송기 노후 [main]

- **판정 보류 사유:** 입력 미확인 — 미확인 입력: 수직반송기 대수 (main)
- **판정 입력:** freight_elevator_count=0, vrc_count=—
- **DD 확인 포인트:** 미확인 입력 확보; 수직반송기 설치 여부·대수·소유(임차인 설치분 원상복구 조건) — 기계도면·현장 확인; 승용 승강기의 화물 운반 사용 여부와 고장 이력

### ⚪ G04. 비상발전기 신뢰성 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** building_age=3
- **적용 임계값:** aging_generator.red=30 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 비상발전기 용량과 냉동설비 비상부하 포함 여부; 부하 운전 시험 기록; 사용승인일 확인 후 연식 재판정

### ⚪ G05. 스프링클러·제연 노후 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** building_age=3
- **적용 임계값:** aging_fire_system.red=20 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 소방 준공도면과 최근 종합정밀점검 지적·시정 여부; 컨버전 소방설계(헤드 형식·수원·펌프) 도서와 소방 인허가 일정; 사용승인일 확인 후 연식 재판정

### ⚪ G06. 지붕 방수·배수 열화 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** building_age=3
- **적용 임계값:** aging_roof.red=15 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 옥상주차장 방수층·보호층 사양과 균열·누수 흔적, 9F 천장 누수 이력 — 9F 창고 위 데크 구간은 SP10과 같은 부위; 준공 후 첫 장마·첫 겨울 누수 하자 처리 내역; 태양광 설치 여부(전기도면 없음); 사용승인일 확인 후 연식 재판정

### ⚪ G07. 야드·램프 포장 열화 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** building_age=3
- **적용 임계값:** aging_pavement.red=20 (default, 검증); aging_pavement.yellow=10 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 램프·하역장 바닥 균열·박리와 신축이음·배수 상태; 하자보수 기간 잔여 여부; 사용승인일 확인 후 연식 재판정

### ⚪ G08. 석면 함유 가능성 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** regulation_flags.asbestos_total_ban_2009=없음
- **DD 확인 포인트:** 미확인 입력 확보; 건축물대장 사용승인일 확인; 컨버전 해체심의 서류의 석면 조사 결과(IM claim:4 해체심의 완료 주장)

### ⚪ G09. 법규 적합성·용도변경 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** building_age=3
- **적용 임계값:** aging_compliance.yellow=20 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 대수선 허가서(취득 여부·조건)와 해체심의 결과 원본; 건축물대장 위반 사항·용도 현황; 사용승인일 확인 후 연식 재판정

### ⚪ G10. CapEx 종합 [main] †IM 기준

- **판정 보류 사유:** 주장값 기반 🟢 격하(†IM 기준) — 미확인 입력: —
- **판정 입력:** building_age=3
- **적용 임계값:** aging_capex.yellow=15 (default, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 컨버전 공사 도급 견적과 예비비, 사업주 직발주분(설계·인허가·감리·전기·소방) 범위; PCA 장기 CAPEX 계획표; 매도인 하자보수 보증 잔여기간과 컨버전 후 하자 책임 구분

### ⚪ SP01. 바닥하중 미달 [main]

- **판정 보류 사유:** 입력 미확인 — 미확인 입력: 바닥 설계하중 (main 1F), 바닥 설계하중 (main 3F), 바닥 설계하중 (main 4F), 바닥 설계하중 (main 5F), 바닥 설계하중 (main 6F), 바닥 설계하중 (main 7F), 바닥 설계하중 (main 8F), 바닥 설계하중 (main 9F)
- **판정 입력:** warehouse_floors.floor_load_tpm2.min=—
- **DD 확인 포인트:** 미확인 입력 확보; 구조일반사항 설계하중표의 층별 값(1F·3~9F); 저온 단열층(바닥 THK200 우레탄) 위 슬래브 마감 하중과 전환 후 바닥 재시공 여부; 바닥 균열·처짐 흔적

### ⚪ SP05. 램프·차량 접근 제약 [main]

- **판정 보류 사유:** 입력 미확인 — 미확인 입력: 램프 경사 (main)
- **판정 입력:** floors_above=10, ramp_slope_pct=—, ramp_type=양방향, ramp_width_m=14.0
- **적용 임계값:** ramp_width.red=7.5 (ramp_type=양방향, 검증)
- **DD 확인 포인트:** 미확인 입력 확보; 램프 확대평면·단면도(A-1201~1208) 또는 준공도면으로 경사(곡선 내측·외측·직선부) 확인; 최상부 오픈 램프 스노우멜팅(A-133 설계 표기)의 준공 시공·작동 여부 — 상세는 SP12; IM '1방향 램프' 기재와 도면 양방향 표기 차이 현장 확인; 40FT·세미트레일러의 곡선부 교행과 램프→하역장 진입 회전

### ⚪ SP09. 하역 동선 기둥 간섭 [main]

- **판정 보류 사유:** 입력 미확인 — 미확인 입력: 램프→하역장 동선 기둥 간섭(대형차) (main 3F), 램프→하역장 동선 기둥 간섭(대형차) (main 4F), 램프→하역장 동선 기둥 간섭(대형차) (main 5F), 램프→하역장 동선 기둥 간섭(대형차) (main 6F), 램프→하역장 동선 기둥 간섭(대형차) (main 7F), 램프→하역장 동선 기둥 간섭(대형차) (main 8F), 램프→하역장 동선 기둥 간섭(대형차) (main 9F)
- **판정 입력:** floors_with_dock_column_conflict=—
- **DD 확인 포인트:** 미확인 입력 확보; 3~9F 램프 착지부→하역장 차로 진입 구간 대형차 회전 궤적; 개구부 양끝 기둥의 기둥보호대 설치 여부; 전환 후 층별 임차인 차량 구성(40FT 비중)

### ⚪ V02. 핵심 스펙 미확인

- **판정 보류 사유:** 임계값 미정 — 미확인 입력: thresholds.yaml: V02 red/yellow
- **판정 입력:** v02.unconfirmed_ratio=0.242
- **DD 확인 포인트:** 미확인 입력 확보; 구조·기계·전기·소방 준공도면 일괄 요청(현 도면은 2021.03 설계 단계 건축도면); 건축물대장·사용승인서; 확보 불가 항목은 현장 실사 범위에 포함

## 6. 리스크 상관관계

- 상관관계 맵에 정의된 관계 중 양쪽이 모두 활성인 쌍이 없다.

## 7. DD 체크리스트

판정 보류(⚪) 항목을 먼저, 미확인 사유별로 묶었다. 자료 요청은 `wonchang_data_request.md` 참조.

<!-- LLM:dd_checklist -->

## 부록 A. 필드별 추출 근거

§1 표의 출처 열과 `w2_05_confirmed_spec.json` 참조. 도면 판독값은 [근거] 링크로 크롭 이미지를 연다.

## 부록 B. 미검증 연쇄 제안

- ['CL04', 'FR04']: <!-- LLM:proposal:0 -->
- ['CL04', 'SP02']: <!-- LLM:proposal:1 -->
- ['CL04', 'SP13']: <!-- LLM:proposal:2 -->

## 갱신 이력

| 일시 | 변경 사유 | 재진입 지점 |
|---|---|---|
| 2026-11-27T08:35:29+09:00 | [SP10·SP11·SP12·SP13·SP14 신규 입력 필드] 최신 룰 기준 재판정 — 10-22 평가 이후 추가된 필드(창고 상부 데크·램프 접합 하부 창고·오픈 램프·스노우멜팅·기계 환기·진입로 폭·통과 높이·Berth·야드 깊이) 보완 판독 반영 — 채팅 지시 | W2-⑤ |
