# bottle-waterer — Session Notes

---

## Session Log

### 2026-07-17 — Initial design (revised)

제품 구조 정정: 흙에 꽂는 드립 스테이크가 아님.
거꾸로 든 병에 달아서 위에서 물을 뿌리는 워터링 로즈 (watering rose).

**구조:**
```
PET병 (거꾸로)
    │ PCO-1881 나사
PART-01 cap-adapter
    │ 중앙: 공기 튜브 (아래→위로 공기 유입)
    │ 외곽: 물 채널 (위→아래로 흐름)
    ↓ press-fit
PART-04 rose-body (점진적 확장 챔버)
    │ PART-03 flow-straightener 내장 (층류 정렬)
    ↓
워터링 로즈 페이스 (Ø1.0–1.5mm 구멍 20–40개)
```

**층류 달성 원칙:**
- 점진적 채널 확장 (반각 < 7°)
- 내부 모서리 곡면 처리 (R >= 1mm)
- flow-straightener로 흐름 방향 정렬
- 구멍 다수 → 구멍당 유속 낮춤 → Re < 2300 유지

Open questions:
- [ ] DP-01: O-ring vs TPU gasket 결정
- [ ] DP-02: honeycomb insert vs integrated channel 결정
- [ ] flow_rate.py 작성 후 구멍 크기/개수 계산
- [ ] 프린터 최소 구멍 크기 테스트 (1.0mm 신뢰성 확인)
