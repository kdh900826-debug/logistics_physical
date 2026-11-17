import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from annot import panel, hstack, vstack, with_legend

PLAN = "input/bucheon/drawings/부천복합물류센터 평면도_All.pdf"
SEC = "input/bucheon/drawings/부천복합물류센터 단면도_All.pdf"
OUT = "output/wf2/bucheon/review_notes"
os.makedirs(OUT, exist_ok=True)

# ---- 1) 1F 램프-저온창고2 접합 ----
RAMP = (633.6, 157, 669.6, 295)
im = panel(PLAN, 1, (560, 25, 900, 400), 220, [
    dict(kind="rect", pt=RAMP, color="red", n=1, at=(651.6, 255)),
    dict(kind="rect", pt=(671.4, 157, 807.2, 270.8), color="blue", n=2, at=(705, 175)),
    dict(kind="line", pt=(670.5, 157, 670.5, 271), color="magenta", n=3, at=(670.5, 240)),
    dict(kind="rect", pt=(808.2, 157.4, 822.6, 313), color="orange", n=4, at=(815.4, 300)),
    dict(kind="line", pt=(807.7, 157, 807.7, 271), color="magenta", n=5, at=(807.7, 240)),
], title="1F 평면도 (A-400-002 평면도-2 상단 '지상1층 평면도')")
im = with_legend(im, "1F 판정 '램프 접합·하부 창고 구역 = 있음'의 근거: 저온창고2가 차량 램프와 벽을 맞대고 있다", [
    (1, "red", "중앙 직선램프 (SLOPE 5.00%) — X12와 X14 사이, X13 기둥열이 램프 한가운데를 지난다. 북측 '차량 진출입구'(G.L+1,800)에서 남측 1F F.L±0 야드까지 내려간다(내려감·올라옴 양방향)."),
    (2, "blue", "저온창고2 (1F F.L+1,000) — 램프 바로 동쪽."),
    (3, "magenta", "접합 ① 램프 동측 벽이 곧 저온창고2 서측 벽이다(벽 하나를 공유). 램프 쪽 물·제설제가 이 벽 하부·이음부로 스며들 수 있다."),
    (4, "orange", "동측 직선램프 (SLOPE 14.09%) — X18~A6 'E.J 설치구간'에 있는 램프."),
    (5, "magenta", "접합 ② 저온창고2 동측 벽(X18~A6 신축이음 구간)에 동측 직선램프가 바로 붙어 있다."),
], conclusion="→ 저온창고2는 서쪽·동쪽 두 벽이 모두 차량 램프와 맞닿는다. 벽·E.J 접합부 방수·후레싱 상세가 DD 포인트.")
im.save(f"{OUT}/SP10_1F_ramp_interface.png")

# ---- 2) B2: 1F 램프 바로 아래 저온창고 (층별 정렬 + 단면) ----
XC = (575, 760)
B1DY = 396.4
p1f = panel(PLAN, 1, (XC[0], 140, XC[1], 330), 200, [
    dict(kind="rect", pt=RAMP, color="red", n=1, at=(651.6, 230)),
], title="① 1F — 중앙 직선램프", strip=(1, (XC[0], 28, XC[1], 50)))
pb1 = panel(PLAN, 0, (XC[0], 536, XC[1], 726), 200, [
    dict(kind="rect", pt=(588, 553, 717, 691), color="green", n=2, at=(600, 630), fill=True),
    dict(kind="rect", pt=(RAMP[0], RAMP[1] + B1DY, RAMP[2], RAMP[3] + B1DY), color="red", dash=True, fill=False),
], title="② B1 — 같은 자리가 'OPEN'", strip=(0, (XC[0], 424, XC[1], 446)))
pb2 = panel(PLAN, 0, (XC[0], 140, XC[1], 330), 200, [
    dict(kind="rect", pt=RAMP, color="red", dash=True, fill=True, n=3, at=(651.6, 230)),
], title="③ B2 — 램프 아래 저온창고", strip=(0, (XC[0], 28, XC[1], 50)))
top = hstack([p1f, pb1, pb2], gap=24)
sec = panel(SEC, 2, (640, 230, 790, 368), 420, [
    dict(kind="rect", pt=(693.6, 296.5, 731, 318.5), color="red", n=4, at=(712, 307)),
    dict(kind="rect", pt=(693.6, 319.5, 731, 346), color="blue", n=5, at=(712, 333)),
    dict(kind="line", pt=(690, 295.5, 735, 295.5), color="orange", n=6, at=(740, 295.5)),
], title="④ 횡단면도-1 (A-400-022) — 수직 관계", strip=(2, (640, 33, 790, 55)))
im = vstack([top, sec], gap=24)
im = with_legend(im, "B2 판정 '램프 접합·하부 창고 구역 = 있음'·'창고 상부 차량 데크 = 있음'의 근거: 1F 램프 슬래브가 곧 B2 저온창고 천장이다", [
    (1, "red", "1F 중앙 직선램프 (5.00%) 범위 — X12~X14 사이(X13 기둥열 중심)."),
    (2, "green", "B1 평면: 같은 범위(와 그 주변)가 'OPEN 저온창고 상부'·'OPEN 전실 상부'로 표기 — B1에는 바닥 슬래브가 없다. 빨간 점선 = 위 램프 위치."),
    (3, "red", "B2 평면: 저온창고 위에 그려진 점선 두 줄이 1F 램프 양쪽 벽과 정확히 같은 위치(상부 구조물 투영선). 점선 아래는 북쪽부터 저온실·저온창고·전실."),
    (4, "red", "단면: 1F 램프 통로(X표 박스). X13 기둥이 가운데를 지난다."),
    (5, "blue", "단면: 그 바로 아래가 B2 바닥부터 1F 슬래브까지 한 공간인 '저온창고' — 중간에 B1 슬래브가 없다."),
    (6, "orange", "단면: 램프 위는 2F 슬래브(상온창고 바닥)가 덮는다 — 비를 직접 맞는 노출 데크가 아니라 실내형 램프."),
], conclusion="→ 누수 경로는 직접 강우보다 차량이 묻혀 오는 눈·빗물·제설제, 바닥 청소수, 램프 배수 트렌치, X13 기둥열 이음부. 아래가 저온창고라 결로·결빙과 겹친다.")
im.save(f"{OUT}/SP10_B2_under_ramp.png")

# ---- 3) 6F: 지붕2 옥상주차장 아래 상온창고 ----
s4 = panel(SEC, 0, (680, 435, 1045, 747), 200, [
    dict(kind="rect", pt=(825.4, 570.8, 973.8, 581.9), color="red", n=1, at=(838, 576)),
    dict(kind="rect", pt=(831.2, 581.9, 972.8, 608.8), color="blue", n=2, at=(940, 595)),
    dict(kind="rect", pt=(757.8, 586.7, 828.8, 594.4), color="orange", n=3, at=(770, 590)),
], title="종단면도-4 (A-400-021 단면도-1 우하단)")
roof = panel(PLAN, 4, (139, 519, 905, 792), 130, [
    dict(kind="rect", pt=(275.7, 552.4, 812.6, 680), color="red", dash=True, fill=False, n=1, at=(478, 600)),
], title="지붕2 평면도 (A-400-005 평면도-5 하단)")
im = vstack([s4, roof], gap=24)
im = with_legend(im, "6F 판정 '창고 상부 차량 데크 = 있음'의 근거: 상온창고 바로 위 지붕이 옥상주차장이다", [
    (1, "red", "지붕2(지붕 F.L EL+56.05) 위 '옥상주차장' — 평면도-5 '옥상주차장2 146대(확장형)'. 승용 주차장(차로 포함)."),
    (2, "blue", "그 바로 아래 6F 상온창고 — 위층 슬래브가 곧 차량 포장면이다."),
    (3, "orange", "6F 하역 차로 쪽 지붕1 위도 옥상주차장1이지만, 그 아래는 창고가 아니라 6F 하역 차로(PATH·BERTH)라 이 필드에서는 제외."),
], conclusion="→ 트럭 야드가 아니라 승용 주차라 하중·주행 빈도는 낮지만, 방수층 손상·루프드레인 막힘·제설제가 아래 상온창고 누수로 이어질 수 있다.")
im.save(f"{OUT}/SP10_6F_rooftop_parking.png")
print("ok")
