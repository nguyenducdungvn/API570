---
id: M6.5
title_vi: Bài tập: soát một bộ WPS – PQR – WPQ
title_en: Exercise: reviewing a WPS – PQR – WPQ package
bok: II (ASME IX)
status: reviewed
updated: 2026-12-10
refs: ASME BPVC Section IX-2023 (bản thi 2027; đã đối chiếu bản 2025), QW-200.1, QW-200.2, QW-153.1, QW-163, QW-322.1, QW-403.8, QW-404.30, QW-406.1, QW-407.1, Tables QW-253, QW-353, QW-433, QW-451.1, QW-452.1(a), QW-452.1(b), QW-452.3, QW-461.9 | API 570 BOK 2027
objectives_vi: Soát một WPS theo PQR hỗ trợ theo trình tự cố định | Phát hiện lỗi thử cơ tính và lỗi xác nhận trên PQR | Soát WPQ và quyết định thợ có được hàn mối hàn sản phẩm không
objectives_en: Review a WPS against its supporting PQR in a fixed sequence | Find mechanical test and certification errors on a PQR | Review a WPQ and decide whether the welder may make a production weld
terms: hồ sơ hàn = welding documentation package | mối hàn sản phẩm = production weld | lỗi soát = review finding | phạm vi ghi trên WPS = range stated on the WPS | còn hiệu lực = continuity of qualification
---
::: dd
## Trình tự 10 bước (dán lên bàn)

1. WPS ghi **số PQR** hỗ trợ chưa? PQR đó có thật và cùng quá trình không?
2. **P-No.** trên WPS có nằm trong P-No. của PQR (QW-424.1)?
3. **Phạm vi T** trên WPS ≤ QW-451.1 tính từ T của PQR (và 1,1T nếu có lớp > ½ in.)?
4. **t tối đa** trên WPS ≤ QW-451.1 tính từ t của PQR?
5. **F-No.** và **A-No.** trùng với PQR?
6. **Gia nhiệt tối thiểu** trên WPS ≥ (gia nhiệt PQR − 100 °F)?
7. **PWHT** trên WPS cùng "ô" QW-407.1 với PQR?
8. Riêng GMAW/GTAW: **khí** cùng loại/tỷ lệ, khí lót có giữ không?
9. PQR: **2 kéo** đạt QW-153, **4 uốn** đúng loại đạt QW-163, có **chữ ký của tổ chức**?
10. WPQ: quá trình, lót, F-No., t, OD, tư thế, số mẫu uốn, **còn hạn 6 tháng**, và **so với mối hàn sản phẩm**.

## Đề bài

**WPS PH-570-01, Rev. 0** (SMAW), dẫn chiếu **PQR PH-PQR-01**

| Mục | Ghi trên WPS |
|---|---|
| Mối nối | Vát chữ V 60°, khe hở chân 1/8 in., không tấm lót |
| Vật liệu cơ bản | P-No. 1 với P-No. 1; chiều dày **3/16 đến 1,5 in.** |
| Kim loại điền đầy | SFA-5.1 E7018, F-No. 4, A-No. 1, Ø 3/32 và 1/8 in.; t tối đa **1,0 in.** |
| Tư thế | Mọi tư thế, hàn đứng lên |
| Gia nhiệt | Tối thiểu **50 °F**, giữa lớp tối đa 500 °F |
| PWHT | **Không** |
| Điện | DCEP, 80–140 A, 21–26 V |

**PQR PH-PQR-01** (SMAW)

| Mục | Ghi trên PQR |
|---|---|
| Vật liệu | SA-106 B, NPS 8 Sch 80, **T = 0,500 in.** (P-1, Gr 1) |
| Kim loại điền đầy | E7018, F-4, A-1; **t = 0,500 in.**; mọi lớp ≤ 1/8 in. |
| Tư thế | 6G, hàn đứng lên |
| Gia nhiệt | **200 °F** |
| PWHT | **1150 °F, 1 h** |
| Kéo 1 | 0,750 × 0,500 in.; tải 24.150 lbf; đứt ở mối hàn |
| Kéo 2 | 0,745 × 0,500 in.; tải 21.000 lbf; đứt ở vật liệu cơ bản |
| Uốn | 2 uốn mặt: không chỉ thị; 2 uốn chân: một chỉ thị hở 3/32 in. |
| Xác nhận | Ký bởi **Phòng thí nghiệm ABC** (đơn vị thuê thử mẫu) |

**WPQ của thợ Nguyễn Văn A**

| Mục | Ghi trên WPQ |
|---|---|
| WPS dùng khi thi | PH-570-01 |
| Mẫu thi | SA-106 B NPS 2 Sch 80 (OD 2,375 in.), t = 0,218 in., **6G**, **không tấm lót**, E7018 |
| Kiểm tra | Ngoại quan đạt; **1 uốn mặt + 1 uốn chân** đạt |
| Phạm vi ghi | t tối đa 0,436 in.; OD **mọi cỡ**; mọi tư thế; **F-1 đến F-4 có lót và không lót** |
| Lần cuối hàn SMAW | **7 tháng trước** |

**Mối hàn sản phẩm cần làm:** ống SA-106 B NPS 6 Sch 160 (0,719 in.), SMAW E7018, tư thế 5G.

Hãy tự làm trước khi mở lời giải.

<details><summary><b>Lời giải</b></summary>

**Soát WPS**

| # | Phát hiện | Căn cứ |
|---|---|---|
| 1 | T tối đa 1,5 in. **sai**. PQR T = 0,500 in. (dòng > 3/8 đến < 3/4) → chỉ được **3/16 đến 1,0 in.** | QW-403.8, Table QW-451.1 |
| 2 | t tối đa 1,0 in. = 2 × 0,500 → **đúng** | QW-404.30 |
| 3 | Gia nhiệt 50 °F **sai**: PQR 200 °F, chỉ được giảm 100 °F → tối thiểu **100 °F** | QW-406.1 |
| 4 | PWHT "không" **sai**: PQR có PWHT 1150 °F (dưới 1330 °F, ô 2); WPS không PWHT (ô 1) cần PQR khác | QW-407.1 |
| 5 | Không tấm lót, mọi tư thế, dòng điện: biến không cốt yếu với quy trình → **không phải lỗi** | Table QW-253 |
| 6 | F-4, A-1, P-1: khớp PQR → **đúng** | QW-404.4, 404.5, 403.11 |

**Soát PQR**

| # | Phát hiện | Căn cứ |
|---|---|---|
| 7 | Kéo 1: 24.150 / 0,375 = **64.400 psi** ≥ 60.000 → đạt | QW-153.1(a) |
| 8 | Kéo 2: 21.000 / 0,3725 = **56.376 psi**, đứt ở vật liệu cơ bản; 0,95 × 60.000 = 57.000 → **không đạt** | QW-153.1(d) |
| 9 | Uốn: số và loại đúng cho T = 0,5 in.; chỉ thị 3/32 in. ≤ 1/8 in. → đạt | Table QW-451.1, QW-163 |
| 10 | Ký xác nhận bởi phòng thí nghiệm **sai**: tổ chức phải tự xác nhận, không thuê ngoài việc xác nhận | QW-200.2(b) |

**Soát WPQ**

| # | Phát hiện | Căn cứ |
|---|---|---|
| 11 | Ống 6G cần **4 mẫu uốn**; chỉ có 2 → mẫu thi chưa đủ | QW-452.1(a) ghi chú 1, QW-302.3 |
| 12 | t tối đa 0,436 in. = 2 × 0,218 → đúng | QW-452.1(b) |
| 13 | OD "mọi cỡ" **sai**: thi OD 2,375 in. (1 đến 2⅞) → từ **1 in.** trở lên | QW-452.3 |
| 14 | F-No. **sai**: thi F-4 không lót → F-1 đến F-4 **có lót** và **F-4 không lót**; không phủ F-1 đến F-3 không lót | QW-433 |
| 15 | 7 tháng không hàn SMAW → **hết hạn** | QW-322.1 |

**Kết luận cho mối hàn sản phẩm:** ống 0,719 in. vượt t tối đa 0,436 in. của thợ; chứng chỉ đã hết hạn; mẫu thi thiếu uốn. Thợ A **không được** hàn mối này. Thợ cần thi gia hạn hoặc thi mới với mẫu cho phạm vi đủ dày (ví dụ t ≥ ½ in., ít nhất 3 lớp). Quy trình cũng chưa dùng được: PQR có một mẫu kéo không đạt và chữ ký xác nhận sai.

</details>

<div class="tip"><b>Mẹo làm bài:</b> đề thi thường chỉ hỏi một lỗi mỗi câu. Đọc phương án, đối chiếu bằng đúng bảng (QW-451.1 cho quy trình, QW-452 cho thợ), và đừng bắt lỗi biến không cốt yếu.</div>
:::

::: cm
## Trình tự soát

1. Dẫn chiếu PQR và quá trình hàn.
2. P-No. (QW-403.11, QW-424.1).
3. Phạm vi T (QW-403.8, QW-451.1; QW-403.9 nếu có lớp > ½ in.).
4. Phạm vi t (QW-404.30).
5. F-No., A-No. (QW-404.4, QW-404.5).
6. Gia nhiệt (QW-406.1).
7. PWHT (QW-407.1; 1330 °F / 1600 °F).
8. Khí (QW-408.2, QW-408.9) với GMAW/GTAW.
9. PQR: số mẫu, kết quả kéo (QW-153), uốn (QW-163), xác nhận của tổ chức (QW-200.2).
10. WPQ: biến cốt yếu của thợ (QW-353 đến QW-356), phạm vi (QW-452, QW-461.9, QW-433), số mẫu, hiệu lực (QW-322).

## Bộ hồ sơ mẫu

WPS PH-570-01 (SMAW, dẫn chiếu PQR PH-PQR-01): P-1 với P-1, T 3/16 – 1,5 in.; E7018 F-4 A-1, t tối đa 1,0 in.; mọi tư thế, hàn lên; gia nhiệt tối thiểu 50 °F; không PWHT; không tấm lót.

PQR PH-PQR-01: SA-106 B, T = 0,500 in.; t = 0,500 in., các lớp ≤ 1/8 in.; 6G; gia nhiệt 200 °F; PWHT 1150 °F / 1 h; kéo 1: 0,750 × 0,500 in., 24.150 lbf, đứt ở mối hàn; kéo 2: 0,745 × 0,500 in., 21.000 lbf, đứt ở vật liệu cơ bản; 2 uốn mặt, 2 uốn chân (một chỉ thị hở 3/32 in.); ký xác nhận bởi phòng thí nghiệm thuê ngoài.

WPQ thợ A: theo WPS PH-570-01; ống OD 2,375 in., t = 0,218 in., 6G, không lót, E7018; ngoại quan đạt; 1 uốn mặt + 1 uốn chân; phạm vi ghi: t ≤ 0,436 in., OD mọi cỡ, mọi tư thế, F-1 đến F-4 có lót và không lót; lần cuối dùng SMAW 7 tháng trước.

Mối hàn sản phẩm: NPS 6 Sch 160 (0,719 in.), SMAW, 5G.

<details><summary><b>Kết quả soát</b></summary>

| Tài liệu | Phát hiện | Căn cứ |
|---|---|---|
| WPS | T max phải là 1,0 in. (2T), không phải 1,5 in. | QW-451.1 |
| WPS | Gia nhiệt tối thiểu phải ≥ 100 °F | QW-406.1 |
| WPS | Không PWHT khác điều kiện PWHT của PQR (dưới nhiệt độ chuyển biến dưới) | QW-407.1 |
| WPS | t max 1,0 in., P-No., F-No., A-No. đúng; tấm lót, tư thế, điện là biến không cốt yếu | QW-253 |
| PQR | Kéo 2 = 56.376 psi < 0,95 × 60.000 = 57.000 psi khi đứt ở vật liệu cơ bản → không đạt | QW-153.1(d) |
| PQR | Uốn đạt (3/32 ≤ 1/8 in.) | QW-163 |
| PQR | Phải do tổ chức xác nhận | QW-200.2(b) |
| WPQ | 6G cần 4 mẫu uốn | QW-452.1(a), QW-302.3 |
| WPQ | OD tối thiểu 1 in. | QW-452.3 |
| WPQ | F-4 không lót chỉ phủ F-1 – F-4 có lót và F-4 không lót | QW-433 |
| WPQ | Hết hiệu lực sau 6 tháng không dùng SMAW | QW-322.1 |
| Sản phẩm | 0,719 in. > 0,436 in. → thợ không đủ phạm vi | QW-452.1(b) |

</details>
:::

::: en
## Review sequence

1. Supporting PQR and process. 2. P-No. 3. T range (QW-451.1, 1.1T rule). 4. t range. 5. F-No., A-No. 6. Preheat (−100 °F max). 7. PWHT category (1330/1600 °F). 8. Gases (GMAW/GTAW). 9. PQR tests and organization certification. 10. WPQ variables, ranges, number of bends, continuity, and the production weld.

## Package

WPS PH-570-01 (SMAW, PQR PH-PQR-01): P-1 to P-1, T 3/16–1.5 in.; E7018 F-4 A-1, t max 1.0 in.; all positions uphill; minimum preheat 50 °F; no PWHT; no backing.

PQR PH-PQR-01: SA-106 B, T = 0.500 in., t = 0.500 in.; 6G; preheat 200 °F; PWHT 1150 °F 1 h; tension 1: 0.750 × 0.500 in., 24,150 lbf, weld break; tension 2: 0.745 × 0.500 in., 21,000 lbf, base metal break; 2 face and 2 root bends (one 3/32 in. opening); certified by the outside test lab.

WPQ welder A: to WPS PH-570-01; pipe OD 2.375 in., t 0.218 in., 6G, no backing; visual OK; one face and one root bend; stated ranges t ≤ 0.436 in., all OD, all positions, F-1 to F-4 with and without backing; last used SMAW 7 months ago.

Production weld: NPS 6 Sch 160 (0.719 in.), SMAW, 5G.

<details><summary><b>Findings</b></summary>

| Document | Finding | Reference |
|---|---|---|
| WPS | T max must be 1.0 in. | QW-451.1 |
| WPS | Minimum preheat must be ≥ 100 °F | QW-406.1 |
| WPS | "No PWHT" differs from the PQR PWHT category | QW-407.1 |
| PQR | Tension 2 = 56,376 psi < 57,000 psi (95 % of 60 ksi) → fails | QW-153.1(d) |
| PQR | Must be certified by the organization | QW-200.2(b) |
| WPQ | 6G requires four bends | QW-452.1(a) |
| WPQ | OD qualified is 1 in. and over | QW-452.3 |
| WPQ | F-4 without backing qualifies F-1–F-4 with backing and F-4 without only | QW-433 |
| WPQ | Expired after 6 months without SMAW | QW-322.1 |
| Production | 0.719 in. > 0.436 in. qualified | QW-452.1(b) |

</details>
:::
