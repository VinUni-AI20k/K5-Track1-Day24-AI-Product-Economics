# Lab Ngày 24 · Kinh tế sản phẩm AI

240 phút trên lớp · Bàn luận theo nhóm, mỗi người tự làm file Excel trên repo riêng · Nhóm trình bày 3 slide cuối buổi · Mỗi người nộp link repo của mình trên LMS

Không cần API key, không cần biết code. Được dùng AI để phản biện bài của bạn, miễn là khai trong AI log và bạn tự quyết sửa hay giữ. Không dán dữ liệu khách hàng thật hay thông tin mật vào công cụ AI công cộng.

## Đề bài

> "Sản phẩm AI này có lãi không? Bán giá bao nhiêu? Có đáng bỏ tiền làm không?" Trả lời bằng con số, trong 3 phút.

Tài liệu CS9 (slide, hướng dẫn, file Excel) soạn cho lịch Khóa 4. Chỗ tài liệu ghi "Ngày 6", "Ngày 13", "Ngày 22", "Ngày 23" là số buổi của K4 (mô hình hiệu quả đầu tư, bảng giám sát token, bài định giá, bảng theo dõi chỉ số và luật xử lý). Bạn chưa có bài nào trong số đó thì dùng cột "Nếu CHƯA CÓ" ở sheet `0_Đầu vào`: mỗi trang đều có lối làm mới.

| Phần | Sheet | Bạn làm ra |
|---|---|---|
| NV0 · Gom đầu vào | `0_Đầu vào` | 6 đầu vào có hay chưa, dùng ở đâu |
| Phần A · Ba báo cáo | `A_Tài chính căn bản` | Kết quả kinh doanh, cân đối kế toán, lưu chuyển tiền tệ 3 tháng của công ty Trợ Lý Xanh; trả lời 3 câu |
| NV1 · Chi phí mỗi việc | `1_Chi phí mỗi việc` | Chi phí phục vụ 1 việc, phần chìm, giá sàn |
| NV2 · Định giá | `2_Định giá` | Gói giá, hai nhóm khách, ba phép thử giá |
| NV3 · Ba kịch bản | `3_Giả định` (nhập), `4_Chỉ số mỗi khách` và `5_Dòng tiền & hiệu quả` (đọc) | LTV, CAC, hoàn vốn, NPV, tháng hết tiền, biến nguy hiểm nhất, mức cảnh báo tự tính |
| NV4 · Quyết định | `7_Quyết định` (dự án nội bộ: thêm `6_Hiệu quả nội bộ`) | Làm / Thử nghiệm nhỏ / Dừng; 5 câu, khoảng 200 chữ |
| NV5 · Trình bày | [`ngay-24/slide-trinh-bay.md`](../ngay-24/slide-trinh-bay.md) | 3 slide: kết luận → bằng chứng → rủi ro |

Sheet `0_Hướng dẫn` là luật chơi, `8_Thang điểm` là thang điểm gốc, `9_Số tham khảo` là giá token và tỷ giá để đối chiếu. Ba sheet này chỉ đọc.

Các phần nối vào nhau:

```
1 việc → Chi phí mỗi việc (NV1) → Giá, hai nhóm khách (NV2) → Doanh thu, giá vốn mỗi khách
                                                                    ↓
          Quyết định + luật xử lý (NV4) ← Độ nhạy, mức cảnh báo ← Ba kịch bản 24 tháng (NV3)
                    ↓
              3 slide (NV5)
```

## Chọn sản phẩm: dự án nhóm hay đề giả định

- **Nhóm đã có dự án chung:** làm trên sản phẩm đó suốt buổi.
- **Nhóm ngồi chung bàn nhưng khác dự án, hoặc chưa có số:** chọn **một** trong [ba đề giả định](02-ba-de-gia-dinh.md) ở Nhiệm vụ 0 và dùng xuyên suốt. Đề cho sẵn số cho sheet 1, 2, 3; Phần A thì mọi người làm giống nhau.
- Không ghép số của đề này vào dự án khác. Ghi lựa chọn ở README mục 1 (dòng **Nguồn số liệu**) và sheet 0, ô E10.

## Nhiệm vụ 0 · Gom đầu vào

5 phút, sheet `0_Đầu vào`.

1. Ở **B5:B10**, chọn `Có` hoặc `Chưa` cho từng đầu vào. Đọc cột C (đã có thì dùng ở đâu) và cột D (chưa có thì làm gì).
2. Ở **E5:E10**, ghi tên file hoặc link bạn **thật sự** dùng. Dòng 10 ghi sản phẩm chung hoặc tên đề đã chọn.
3. Chỉ đánh `Có` khi đầu vào tồn tại và sẽ dùng trong bài. Mỗi đầu vào `Có` được dùng thật cộng 2 điểm thưởng ([RUBRIC](../RUBRIC.md#điểm-thưởng-tối-đa-10)); đánh `Có` mà không dùng thì không được gì.
4. Điền README mục 1.

## Cách dùng file Excel

| Bạn thấy | Làm gì |
|---|---|
| Ô **vàng** | Nhập bài làm. Vài ô có sẵn mặc định (hệ số, lãi suất 15%, kịch bản lạc quan và xấu): chỉ đổi khi có lý do, và ghi lý do |
| Ô **xanh lá nhạt** | Công thức, đã khoá. Chỉ đọc |
| Chữ xám ở cột "Gợi ý" | Cách lấy số và số của **bản mẫu** (trợ lý trả lời tin nhắn cho cửa hàng nhỏ). Không phải số của bạn |
| `Chưa điền` | Còn ô vàng trống ở trang này hoặc trang trước. Đừng đọc kết quả |
| `Xem lại`, `Cần kế hoạch cắt giảm` | Câu hỏi để soát: nhập sai thì sửa; số đúng thì giữ và giải thích ở sheet 7 |
| `Chưa đủ sốc` | Kịch bản xấu chưa đủ xấu (sheet 3) |

**Đơn vị.**
- Sheet A: **triệu đồng**. 150 triệu gõ `150`.
- Sheet 1 trở đi: **đồng**. 150 triệu gõ `150000000`. Không gõ chữ "triệu", không gõ dấu chấm phân cách hàng nghìn.
- Ngoại lệ: bảng độ nhạy ở sheet 5 (dòng 56–68) hiện NPV bằng **triệu đồng**.
- Phần trăm gõ kèm `%`, ví dụ `5%`. Số thập phân theo máy: `0,4` hoặc `0.4`. Gõ xong mà ô không nhận là số thì thử dấu còn lại.

**Nguồn.** Mỗi số có nguồn hoặc lý do ở cột "Nguồn / lý do" cùng dòng:
- **[TỰ ĐO]** số bạn đo (ví dụ chạy thử 5 câu hỏi, đọc token trên trang quản lý API);
- **[TỰ TÍNH]** số tính từ mô hình này hay bài trước, ghi tên file;
- **[NGÀNH]** chỉ khi có nguồn cụ thể (tên báo cáo, link);
- chưa có bằng chứng: `Giả định: … vì … · sẽ đo bằng …`;
- dùng đề giả định: `Đề bài 2, trang 1`. Không gắn nhãn "tự đo" cho số của đề.

**Lưu file.** Làm bằng Excel, LibreOffice hoặc Google Sheets, theo [bảng trong SUBMISSION](../SUBMISSION.md). Giữ đúng tên `ngay-24/CS9_Workshop.xlsx`, không đổi tên hay xoá sheet. Script đọc số đã tính lúc lưu: sửa xong thì lưu rồi mới chạy `tom_tat.py`.

**Làm việc trong nhóm.** Mỗi người một file. Khi bàn, người giữ vai **Tính số** đọc to kết quả của mình (`python3 scripts/tom_tat.py`), các bạn so với file của mình. Cùng sản phẩm, cùng đầu vào mà ra số khác nhau thì có người nhập sai đơn vị: tìm ra trước khi đi tiếp.

## Sáu luật của bài

1. **Một việc trước, giá sau.** Mọi phép tính bắt đầu từ "1 việc" của sản phẩm là gì.
2. **Chi phí mỗi việc không chỉ là tiền token.** Người kiểm tra, gọi lại khi lỗi, đánh giá, hạ tầng, lưu nhật ký thường lớn hơn tiền gọi mô hình nhiều lần.
3. **Neo giá vào lương hoặc chi phí thuê ngoài**, không neo vào giá ChatGPT.
4. **LTV tính trên lợi nhuận gộp**, không tính trên doanh thu. Một khách có lãi chưa có nghĩa công ty đủ tiền.
5. **Ba kịch bản, kịch bản xấu là cú sốc thật.** Biến nguy hiểm nhất là biến bạn phải theo dõi đầu tiên.
6. **Quyết định bằng số.** "Dừng" là kết luận hợp lệ nếu bảo vệ được bằng số. Không sửa giả định để ô chuyển sang "Đạt".

## Phản biện bằng AI

Cuối mỗi phần, tài liệu có một câu lệnh mẫu để AI phản biện. Quy tắc chung: dán số **của bạn**, yêu cầu AI chỉ ra chỗ yếu và đặt câu hỏi, **không** đưa đáp án, không bịa số, không đổi quyết định thay bạn. Bạn đối chiếu với số và nguồn, sửa nếu có căn cứ, rồi ghi vào AI log.
