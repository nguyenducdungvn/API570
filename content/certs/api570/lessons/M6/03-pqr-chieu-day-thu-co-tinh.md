---
id: M6.3
title_vi: PQR: phạm vi chiều dày và thử cơ tính
title_en: PQR: thickness ranges and mechanical tests
bok: II (ASME IX)
status: reviewed
updated: 2026-12-10
refs: ASME BPVC Section IX-2023 (bản thi 2027; đã đối chiếu bản 2025), QW-150, QW-151.1, QW-151.2, QW-153.1, QW-160, QW-161, QW-163, QW-202.2, QW-403.9, Table QW-451.1 | API 570 BOK 2027 (number and type of mechanical tests, acceptance of results)
objectives_vi: Tính phạm vi chiều dày vật liệu cơ bản T và kim loại mối hàn t mà PQR cho phép | Xác định số và loại mẫu kéo, mẫu uốn PQR cần có | Đánh giá kết quả kéo theo QW-153 và uốn theo QW-163 | Áp dụng giới hạn 1,1T của QW-403.9
objectives_en: Calculate the base metal (T) and weld metal (t) ranges qualified by a PQR | Determine the number and type of tension and bend specimens | Judge tension results to QW-153 and bend results to QW-163 | Apply the 1.1T limit of QW-403.9
terms: mẫu kéo tiết diện giảm = reduced-section tension specimen | uốn mặt = face bend | uốn chân = root bend | uốn cạnh = side bend | bề mặt lồi = convex surface | khuyết tật hở = open discontinuity | giới hạn bền kéo tối thiểu = minimum specified tensile strength | đứt ở kim loại cơ bản = break in base metal | phạm vi đánh giá = range qualified
---
::: dd
## Bảng QW-451.1 gói trong năm dòng

T là **chiều dày mẫu thử** PQR, t là **chiều dày kim loại mối hàn đã đắp** (không tính phần nhô).

| T mẫu thử (in.) | T tối thiểu | T tối đa | t tối đa | Mẫu kéo | Mẫu uốn |
|---|---|---|---|---|---|
| dưới 1/16 | T | 2T | 2t | 2 | 2 mặt + 2 chân |
| 1/16 đến 3/8 | 1/16 | 2T | 2t | 2 | 2 mặt + 2 chân |
| trên 3/8 đến dưới 3/4 | 3/16 | 2T | 2t | 2 | 2 mặt + 2 chân |
| 3/4 đến dưới 1½ | 3/16 | 2T | 2t nếu t < 3/4; 2T nếu t ≥ 3/4 | 2 | 4 uốn cạnh |
| 1½ đến 6 | 3/16 | 8 | 2t nếu t < 3/4; 8 nếu t ≥ 3/4 | 2 | 4 uốn cạnh |
| trên 6 | 3/16 | 1,33T | 2t nếu t < 3/4; 1,33T nếu t ≥ 3/4 | 2 | 4 uốn cạnh |

Từ **T ≥ 3/8 in.** được thay 2 mặt + 2 chân bằng **4 uốn cạnh** (ghi chú 5).

## Ví dụ làm tay

**Ví dụ 1.** PQR SMAW, ống dày T = 0,500 in., t = 0,500 in.
→ Dòng "trên 3/8 đến dưới 3/4": T đạt **0,1875 đến 1,000 in.**, t tối đa **1,000 in.** Cần **2 kéo + 2 mặt + 2 chân** (hoặc 4 cạnh).

**Ví dụ 2.** PQR T = 1,000 in., t = 1,000 in. → T đạt **3/16 đến 2,000 in.**, t ≥ 3/4 nên t tối đa **2,000 in.** Cần **2 kéo + 4 uốn cạnh**.

**Ví dụ 3.** Như ví dụ 2 nhưng có **một lớp dày 0,6 in.** (SMAW) → QW-403.9: T tối đa còn **1,1 × 1,000 = 1,100 in.**

**Ví dụ 4.** PQR T = 0,250 in. → T đạt **1/16 đến 0,500 in.** WPS ghi phạm vi 1/16 đến 0,625 in. là **sai**.

<div class="sim" data-sim="ix-calc"></div>

## Thử kéo (QW-150, QW-153)

- Mỗi PQR rãnh cần **2 mẫu kéo**. Dày tới **1 in.** dùng mẫu **toàn chiều dày**; dày hơn 1 in. được cắt thành nhiều mẫu, mỗi bộ coi như một phép thử.
- **Đạt** khi bền kéo **không nhỏ hơn bền kéo tối thiểu quy định** (SMTS) của vật liệu cơ bản.
- Nếu mẫu **đứt ở vật liệu cơ bản**, ngoài mối hàn và đường chảy, thì vẫn đạt khi bền kéo **không thấp hơn quá 5 %** so với SMTS.

Ví dụ SA-106 B (SMTS 60 ksi): 61,2 ksi đứt ở mối hàn → **đạt**. 58,0 ksi đứt ở mối hàn → **không đạt**. 57,5 ksi đứt ở vật liệu cơ bản → 57,5 ≥ 0,95 × 60 = 57,0 → **đạt**. 56,5 ksi đứt ở vật liệu cơ bản → **không đạt**.

Bền kéo = tải đứt / diện tích. Ví dụ mẫu 0,750 × 0,500 in. (0,375 in²) đứt ở 24.000 lbf → 64.000 psi.

## Thử uốn (QW-160, QW-163)

- **Uốn mặt**: mặt hàn rộng hơn nằm ở mặt lồi. **Uốn chân**: chân mối hàn ở mặt lồi. **Uốn cạnh**: mặt cắt ngang ở mặt lồi (dùng cho mẫu dày).
- **Đạt** khi trên mặt lồi **không có khuyết tật hở nào dài quá 1/8 in. (3 mm)** theo mọi hướng, trong mối hàn và vùng ảnh hưởng nhiệt.
- Vết nứt ở **góc mẫu** không tính, **trừ khi** rõ ràng do không ngấu, ngậm xỉ hay khuyết tật bên trong.

<div class="trap"><b>Bẫy:</b> PQR không cần chụp ảnh phóng xạ. RT/UT là cách thay thế cho <b>thợ hàn</b> (WPQ), không thay thử cơ tính của <b>quy trình</b>. Một PQR ghi "RT đạt" mà không có mẫu uốn là <b>thiếu</b>.</div>

<div class="tip"><b>Tóm tắt:</b> T &lt; 3/8 → 2T tối đa, uốn mặt + chân; 3/4 trở lên → 4 uốn cạnh. Tối thiểu 3/16 in. khi T > 3/8. Kéo ≥ SMTS (hoặc ≥ 95 % nếu đứt ở vật liệu cơ bản). Uốn: không khuyết tật hở > 1/8 in.</div>

<div class="tip"><b>Phiên bản:</b> đã đối chiếu với ASME IX-2023 (bản đề thi 2027) và bản 2025: Table QW-451.1, QW-153.1 và tiêu chí uốn QW-163 (1/8 in., góc mẫu không tính) giống nhau; bản 2025 chỉ viết lại cách trình bày QW-163.</div>
:::

::: cm
## Table QW-451.1: phạm vi chiều dày và số mẫu (mối hàn rãnh, uốn ngang)

| Chiều dày mẫu T, in. (mm) | T min | T max | t max | Kéo (QW-150) | Uốn |
|---|---|---|---|---|---|
| < 1/16 (1,5) | T | 2T | 2t | 2 | 2 mặt, 2 chân |
| 1/16 – 3/8 (1,5 – 10), bao gồm | 1/16 (1,5) | 2T | 2t | 2 | 2 mặt, 2 chân [ghi chú 5] |
| > 3/8 – < 3/4 (10 – 19) | 3/16 (5) | 2T | 2t | 2 | 2 mặt, 2 chân [ghi chú 5] |
| 3/4 – < 1½ (19 – 38) | 3/16 (5) | 2T | 2t khi t < 3/4; 2T khi t ≥ 3/4 | 2 [ghi chú 4] | 4 cạnh |
| 1½ – 6 (38 – 150), bao gồm | 3/16 (5) | 8 (200) [ghi chú 3] | 2t khi t < 3/4; 8 (200) khi t ≥ 3/4 | 2 [ghi chú 4] | 4 cạnh |
| > 6 (150) | 3/16 (5) | 1,33T | 2t khi t < 3/4; 1,33T khi t ≥ 3/4 | 2 [ghi chú 4] | 4 cạnh |

Ghi chú (tóm tắt): (1) QW-403.9 hạn chế thêm; QW-202.2, 202.3, 202.4 có miễn trừ. (3) giới hạn 8 in. áp dụng cho SMAW, SAW, GMAW, PAW, LLBW, GTAW. (4) mẫu nhiều mảnh khi dày > 1 in. theo QW-151. (5) được thay mặt + chân bằng 4 uốn cạnh khi T ≥ 3/8 in. (6) mẫu dày > 6 in. phải hàn hết chiều dày.

## Thử kéo

- QW-151.1/151.2: mẫu tiết diện giảm; đến 1 in. dùng mẫu toàn chiều dày; trên 1 in. được dùng nhiều mẫu, mỗi bộ đại diện cho một phép thử toàn chiều dày.
- QW-153.1: bền kéo không nhỏ hơn (a) SMTS của vật liệu cơ bản; (b) SMTS của vật liệu yếu hơn nếu hai vật liệu khác nhau; (c) SMTS của kim loại hàn nếu Code cho phép kim loại hàn có độ bền thấp hơn; (d) nếu mẫu đứt ở vật liệu cơ bản ngoài mối hàn hoặc đường chảy, chấp nhận khi bền kéo không thấp hơn quá 5 % SMTS của vật liệu cơ bản.

## Thử uốn

- QW-161: mẫu uốn ngang mặt, chân, cạnh; mặt là mặt có bề rộng mối hàn lớn hơn.
- QW-163: mối hàn và HAZ phải nằm hoàn toàn trong phần bị uốn; không khuyết tật hở nào trong mối hàn hoặc HAZ vượt 1/8 in. (3 mm) theo mọi hướng trên mặt lồi; khuyết tật ở góc mẫu không tính trừ khi do không ngấu, ngậm xỉ hoặc khuyết tật bên trong.

## Trình tự soát phần thử của PQR

1. Xác định T và t trên PQR → dòng tương ứng của QW-451.1 → phạm vi T, t.
2. So phạm vi ghi trên WPS (kể cả 1,1T nếu có lớp > ½ in. với SMAW, SAW, GMAW).
3. Đếm mẫu: 2 kéo; 4 uốn đúng loại.
4. Kéo: so với SMTS của vật liệu (Table QW/QB-422), xét vị trí đứt.
5. Uốn: không khuyết tật hở > 1/8 in.
6. PQR có chữ ký xác nhận của tổ chức.

<div class="sim" data-sim="ix-calc"></div>

<div class="tip"><b>Tóm tắt:</b> phạm vi T và t theo QW-451.1; 2 kéo + 4 uốn; kéo ≥ SMTS, hoặc ≥ 0,95 SMTS khi đứt ở vật liệu cơ bản; uốn ≤ 1/8 in.</div>

:::

::: en
## Table QW-451.1 (groove welds, transverse bends)

| Coupon T, in. | T min | T max | t max | Tension | Bends |
|---|---|---|---|---|---|
| < 1/16 | T | 2T | 2t | 2 | 2 face, 2 root |
| 1/16 – 3/8 incl. | 1/16 | 2T | 2t | 2 | 2 face, 2 root |
| > 3/8 – < 3/4 | 3/16 | 2T | 2t | 2 | 2 face, 2 root |
| 3/4 – < 1½ | 3/16 | 2T | 2t if t < 3/4; 2T if t ≥ 3/4 | 2 | 4 side |
| 1½ – 6 incl. | 3/16 | 8 | 2t if t < 3/4; 8 if t ≥ 3/4 | 2 | 4 side |
| > 6 | 3/16 | 1.33T | 2t if t < 3/4; 1.33T if t ≥ 3/4 | 2 | 4 side |

Four side bends may replace face and root bends when T ≥ 3/8 in. QW-403.9 (SMAW, SAW, GMAW): if any pass exceeds ½ in., T max = 1.1T.

## Tension (QW-153.1)

Pass when tensile strength ≥ SMTS of the base metal. A break in the base metal outside the weld or fusion line is acceptable if the strength is not more than 5 % below SMTS. Full-thickness specimens up to 1 in.; multiple specimens may be used above 1 in.

## Bends (QW-163)

No open discontinuity in the weld or HAZ exceeding 1/8 in. (3 mm) in any direction on the convex surface. Corner openings are disregarded unless caused by lack of fusion, slag or other internal discontinuities.

<div class="sim" data-sim="ix-calc"></div>

<div class="tip"><b>Summary:</b> T and t ranges from QW-451.1; two tension plus four bends; tension ≥ SMTS (or ≥ 95 % with a base metal break); bend openings ≤ 1/8 in.</div>

<div class="tip"><b>Edition:</b> checked against ASME IX-2023 (the 2027 exam edition) and 2025: Table QW-451.1, QW-153.1 and the QW-163 bend criteria are the same; 2025 only rewrote the wording of QW-163.</div>
:::
