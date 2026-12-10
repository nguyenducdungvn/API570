---
id: M6.4
title_vi: WPQ: sát hạch và phạm vi của thợ hàn
title_en: WPQ: welder qualification and ranges
bok: II (ASME IX)
status: reviewed
updated: 2026-12-10
refs: ASME BPVC Section IX-2023 (bản thi 2027; đã đối chiếu bản 2025), QW-301.2, QW-302.1–302.4, QW-303, QW-304, QW-191.1.2.2, QW-321, QW-322, QW-351, Tables QW-353, QW-354, QW-355, QW-356, QW-423.1, QW-433, QW-452.1(a), QW-452.1(b), QW-452.3, QW-461.9 | API 570 BOK 2027 (determine that the welder is qualified to make a production weld)
objectives_vi: Nắm biến cốt yếu của thợ hàn cho bốn quá trình | Tính chiều dày kim loại mối hàn và đường kính ống thợ được hàn | Tra tư thế được công nhận theo QW-461.9 | Xác định số mẫu uốn, khi nào được thay bằng RT/UT | Áp dụng quy tắc hết hạn 6 tháng, thu hồi, gia hạn và thi lại
objectives_en: Know welder essential variables for the four processes | Calculate weld metal thickness and pipe diameter qualified | Look up positions qualified in QW-461.9 | Determine bend specimens and when RT/UT may replace them | Apply the 6-month expiration, revocation, renewal and retest rules
terms: thợ hàn = welder | thợ vận hành máy hàn = welding operator | tư thế hàn = welding position | hàn ống cố định ngang = 5G position | ống nghiêng 45° cố định = 6G position | kiểm tra thể tích = volumetric NDE | hết hạn = expiration | thu hồi = revocation | gia hạn = renewal | thi lại ngay = immediate retest | hướng hàn đứng = vertical progression
---
::: dd
## Thợ hàn bị "trói" bởi những gì

Với thợ hàn chỉ có **biến cốt yếu**. Đổi một biến là phải thi lại (QW-351). Với SMAW (Table QW-353) có bảy biến:

| Biến | Nghĩa |
|---|---|
| QW-402.4 | **Bỏ tấm lót** (thi có lót thì chưa được hàn không lót) |
| QW-403.16 | Đường kính ống ngoài phạm vi QW-452.3 |
| QW-403.18 | Đổi P-No. (nhưng QW-423.1 cho rộng: thi P-1 đến P-15F, 34, 41–46, 81 thì được hàn tất cả nhóm đó) |
| QW-404.15 | Đổi F-No. (QW-433 cho rộng) |
| QW-404.30 | Chiều dày kim loại mối hàn ngoài QW-452.1(b) |
| QW-405.1 | Thêm tư thế ngoài QW-461.9 |
| QW-405.3 | Đổi hướng hàn đứng lên ↔ xuống |

- **GTAW** (QW-356) thêm: thêm/bớt kim loại điền đầy (404.14), vòng chèn (404.22), dạng sản phẩm (404.23), bỏ khí lót (408.8), dòng điện/cực tính (409.4).
- **GMAW** (QW-355) thêm: 404.32 (ngắn mạch), bỏ khí lót (408.8), **dạng chuyển dịch** (409.2).
- **SAW** (QW-354): 403.16, 403.18, 404.15, 404.30, 405.1.

## P-No.: thi một nhóm, hàn cả "họ"

Đề chỉ có P-1, 3, 4, 5, 8, mà tất cả nằm trong hàng "P-No. 1 đến P-No. 15F…" của QW-423.1. Vậy thợ thi trên **SA-106 B (P-1)** thì được hàn cả **P-8 inox** và ngược lại, **với điều kiện F-No. phù hợp**.

## F-No.: que khó phủ que dễ (QW-433)

- F-4 (E7018) **có lót** → được F-1, F-2, F-3, F-4 **có lót**. Muốn hàn không lót phải thi không lót.
- F-4 **không lót** → được F-1 đến F-4 có lót, cộng **F-4 không lót** (không phủ F-1, F-2, F-3 không lót).
- F-3 (E6010) không lót → F-1, F-2, F-3 có lót, F-3 không lót.
- F-5 chỉ phủ F-5; F-6 (dây trần) chỉ phủ F-6.

## Chiều dày (QW-452.1(b))

- Mọi trường hợp: tối đa **2t** (t là kim loại thợ đó đắp).
- Nếu **t ≥ ½ in. và ít nhất 3 lớp**: **không giới hạn** ("tối đa theo chiều dày được hàn").

Ví dụ: thợ đắp 0,25 in. → được hàn tới **0,50 in.** Đắp 0,60 in. bằng 4 lớp → **không giới hạn**. Đắp 0,60 in. bằng 2 lớp → **1,20 in.**

## Đường kính (QW-452.3)

| OD ống thi | OD được hàn |
|---|---|
| dưới 1 in. | từ cỡ đã thi trở lên |
| 1 đến 2⅞ in. | từ **1 in.** trở lên |
| trên 2⅞ in. (NPS 2½) | từ **2⅞ in.** trở lên |

## Tư thế (QW-461.9, mối hàn rãnh)

| Thi | Tấm và ống > 24 in. | Ống ≤ 24 in. |
|---|---|---|
| Tấm 1G | F | F (ống ≥ 2⅞ in.) |
| Tấm 2G | F, H | F, H (ống ≥ 2⅞ in.) |
| Tấm 3G | F, V | F (ống ≥ 2⅞ in.) |
| Tấm 3G + 4G | F, V, O | F (ống ≥ 2⅞ in.) |
| Ống 2G | F, H | F, H |
| Ống 5G | F, V, O | F, V, O |
| Ống **6G** hoặc 2G + 5G | **Tất cả** | **Tất cả** |

<div class="trap"><b>Bẫy:</b> thi trên <b>tấm</b> 3G và 4G chỉ được hàn ống ≤ 24 in. ở tư thế <b>bằng</b>. Muốn hàn ống đứng và trần phải thi trên ống 5G hoặc 6G.</div>

## Kiểm tra mẫu thi

- **Ngoại quan** (QW-302.4) trước khi cắt mẫu.
- **Uốn** theo QW-452.1(a): t < 3/8 in. → 1 mặt + 1 chân; 3/8 đến < 3/4 → 2 cạnh (được thay 1 mặt + 1 chân); ≥ 3/4 → 2 cạnh. Ống **5G, 6G** → **4 mẫu uốn**; 2G + 5G trên một ống → 6 mẫu.
- Hoặc **RT/UT** (QW-304) cho SMAW, SAW, GTAW, GMAW, **trừ GMAW ngắn mạch khi chụp phim**. Chiều dài tối thiểu **6 in.**, ống thì cả chu vi (ống nhỏ tối đa 4 mẫu). Tiêu chí QW-191.

Tiêu chí RT nhanh (QW-191.1.2.2): **nứt, không ngấu, không thấu là loại ngay**. Chỉ thị dài: tới 1/8 in. khi t ≤ 3/8; t/3 khi 3/8 < t ≤ 2¼; 3/4 in. khi t > 2¼. Rỗ tròn: tối đa 20 % t hoặc 1/8 in., lấy số nhỏ hơn.

## Hạn dùng (QW-322)

- **Hết hạn** khi **quá 6 tháng không dùng quá trình đó**. Hàn tay hay bán tự động đều giữ hạn cho cả hai.
- **Thu hồi** khi có lý do cụ thể nghi ngờ tay nghề; chỉ thu hồi phần bị nghi ngờ.
- **Gia hạn** (hết hạn do 6 tháng): hàn **một mẫu** bất kỳ (tấm hoặc ống, vật liệu, chiều dày, tư thế nào cũng được) đạt là khôi phục toàn bộ phạm vi cũ.
- Bị **thu hồi** thì phải **thi lại** đúng loại.

## Thi lại (QW-321)

- Thi lại **ngay**: hàn **2 mẫu liên tiếp** cho mỗi tư thế trượt, **cả hai** phải đạt.
- Thi lại bằng RT/UT: tấm 2 mẫu × 6 in.; ống tổng 12 in.
- Sau khi được đào tạo thêm: thi **một** mẫu mới cho mỗi tư thế trượt.

<div class="sim" data-sim="ix-calc"></div>

<div class="tip"><b>Tóm tắt:</b> thợ = chỉ biến cốt yếu (lót, đường kính, P-No., F-No., t, tư thế, hướng đứng). t: 2t, hoặc không giới hạn khi t ≥ ½ in. và ≥ 3 lớp. OD: &lt; 1 / 1 / 2⅞. 6G = tất cả. 6 tháng không dùng là hết hạn.</div>

<div class="tip"><b>Phiên bản:</b> đã đối chiếu với ASME IX-2023 (bản đề thi 2027) và bản 2025: Table QW-452.1(b), QW-452.3, QW-461.9 giống nhau; bản 2025 chỉ đổi P-No. 53 thành 54 ở QW-304, QW-305.</div>
:::

::: cm
## Biến cốt yếu của thợ hàn

| Biến | SMAW QW-353 | SAW QW-354 | GMAW QW-355 | GTAW QW-356 |
|---|---|---|---|---|
| 402.4 bỏ tấm lót | X | — | X | X |
| 403.16 đường kính ống | X | X | X | X |
| 403.18 P-No. | X | X | X | X |
| 404.14 ± kim loại điền đầy | — | — | — | X |
| 404.15 F-No. | X | X | X | X |
| 404.22 ± vòng chèn | — | — | — | X |
| 404.23 dạng sản phẩm | — | — | — | X |
| 404.30 t kim loại đắp | X | X | X | X |
| 404.32 giới hạn t (ngắn mạch) | — | — | X | — |
| 405.1 thêm tư thế | X | X | X | X |
| 405.3 hướng hàn đứng | X | — | X | X |
| 408.8 bỏ khí lót | — | — | X | X |
| 409.2 dạng chuyển dịch | — | — | X | — |
| 409.4 dòng/cực tính | — | — | — | X |

## Vật liệu và kim loại điền đầy

- QW-423.1: vật liệu thi thuộc P-1 đến P-15F, P-34, P-41 đến P-46 hoặc P-81 → đạt cho mọi tổ hợp vật liệu trong nhóm đó.
- QW-433: F-No. "đạt với" và "đạt cho". F-4 có lót → F-1 đến F-4 có lót; F-4 không lót → F-1 đến F-4 có lót và F-4 không lót; F-3 không lót → F-1 đến F-3 có lót và F-3 không lót; F-5 ↔ F-5; F-6 ↔ F-6.

## Phạm vi chiều dày và đường kính

- QW-452.1(b): t bất kỳ → 2t; t ≥ ½ in. (13 mm) với tối thiểu 3 lớp → tối đa theo chiều dày được hàn.
- QW-452.3: OD < 1 in. → từ cỡ đã thi; 1 – 2⅞ in. → từ 1 in.; > 2⅞ in. → từ 2⅞ in.; tối đa không giới hạn.

## Kiểm tra mẫu (QW-302, QW-304)

- QW-302.4 ngoại quan; QW-302.1 thử cơ tính theo QW-452.1(a): t < 3/8 in. → 1 mặt + 1 chân; 3/8 – < 3/4 → 2 cạnh (thay được bằng 1 mặt + 1 chân); ≥ 3/4 → 2 cạnh. 5G/6G → tổng 4 mẫu; 2G + 5G một mẫu ống → 6 mẫu.
- QW-302.3: ống 1G/2G cắt 2 mẫu; 5G/6G cắt 4 mẫu, tất cả phải đạt.
- QW-304: thay bằng kiểm tra thể tích (QW-191) cho SMAW, SAW, GTAW, PAW, GMAW (trừ ngắn mạch khi chụp phim). QW-302.2: chiều dài tối thiểu 6 in., gồm cả chu vi ống; ống nhỏ không quá 4 mẫu liên tiếp. QW-304.1: có thể dùng 6 in. của mối hàn sản phẩm đầu tiên.

## Tiêu chí RT cho mẫu sát hạch (QW-191.1.2.2)

- Loại: mọi chỉ thị là nứt, không ngấu, không thấu.
- Chỉ thị kéo dài: > 1/8 in. khi t ≤ 3/8 in.; > t/3 khi 3/8 < t ≤ 2¼ in.; > 3/4 in. khi t > 2¼ in.
- Nhóm chỉ thị thẳng hàng: tổng chiều dài > t trong chiều dài 12t (trừ khi khoảng cách > 6L).
- Rỗ tròn: tối đa 20 % t hoặc 1/8 in., lấy giá trị nhỏ hơn.

## Hạn, thu hồi, gia hạn, thi lại

- QW-322.1: còn hiệu lực khi chưa quá 6 tháng kể từ lần cuối dùng quá trình đó.
- QW-322.2: thu hồi khi có lý do cụ thể; các phạm vi khác vẫn hiệu lực.
- QW-322.3(a): gia hạn bằng một mẫu bất kỳ đạt QW-301/302, khôi phục mọi phạm vi trước đó; có thể làm trên sản phẩm.
- QW-322.3(b): bị thu hồi thì thi lại bằng mẫu phù hợp với phạm vi bị thu hồi.
- QW-321: thi lại ngay → 2 mẫu liên tiếp mỗi tư thế trượt; RT/UT → tấm 2 × 6 in., ống tổng 12 in. (ống nhỏ tối đa 8 mẫu); sau đào tạo thêm → một mẫu mới.

<div class="sim" data-sim="ix-calc"></div>

<div class="tip"><b>Tóm tắt:</b> soát WPQ: quá trình, lót, P-No., F-No., t, OD, tư thế, hướng đứng, kết quả thử và chứng nhận còn hạn.</div>

:::

::: en
## Welder essential variables

SMAW (QW-353): 402.4 backing deleted, 403.16 pipe diameter, 403.18 P-No., 404.15 F-No., 404.30 t, 405.1 position, 405.3 vertical progression. GTAW (QW-356) adds 404.14, 404.22, 404.23, 408.8, 409.4. GMAW (QW-355) adds 404.32, 408.8, 409.2 transfer mode. SAW (QW-354): 403.16, 403.18, 404.15, 404.30, 405.1.

## Ranges

- P-No. (QW-423.1): P-1 to P-15F, 34, 41–46, 81 qualify each other.
- F-No. (QW-433): e.g. F-4 with backing qualifies F-1 to F-4 with backing; without backing must be tested without backing.
- Thickness (QW-452.1(b)): 2t; unlimited when t ≥ ½ in. with at least 3 layers.
- Diameter (QW-452.3): < 1 in. → size welded; 1–2⅞ in. → 1 in. min; > 2⅞ in. → 2⅞ in. min.
- Positions (QW-461.9): pipe 6G or 2G + 5G qualifies all; plate 3G + 4G qualifies F, V, O on plate but only F on pipe ≤ 24 in.

## Testing

Bends per QW-452.1(a) (t < 3/8: face + root; ≥ 3/8: side bends; 5G/6G: four bends) or volumetric NDE per QW-304 (not GMAW short-circuit by RT), 6 in. minimum. RT acceptance QW-191.1.2.2: no cracks, lack of fusion or penetration; elongated ≤ 1/8 in. (t ≤ 3/8), t/3, or 3/4 in.; rounded ≤ 20 % t or 1/8 in.

## Validity

Expires after 6 months without using the process (QW-322.1). Revocation for a specific reason. Renewal by one test coupon of any kind restores previous ranges. Immediate retest: two consecutive coupons per failed position.

<div class="sim" data-sim="ix-calc"></div>

<div class="tip"><b>Summary:</b> check process, backing, P-No., F-No., t, OD, position, progression, test results and continuity.</div>

<div class="tip"><b>Edition:</b> checked against ASME IX-2023 (the 2027 exam edition) and 2025: Tables QW-452.1(b), QW-452.3 and QW-461.9 are the same; 2025 only renames P-No. 53 to 54 in QW-304/305.</div>
:::
