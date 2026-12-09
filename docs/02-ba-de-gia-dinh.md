# Ba đề bài giả định

Dùng khi nhóm chưa có dự án chung, hoặc ngồi chung bàn nhưng khác dự án: **chọn 1 trong 3 đề** ở Nhiệm vụ 0 và dùng xuyên suốt buổi. Nguồn: tài liệu CS9, "Ba đề bài giả định".

- Mỗi đề cho sẵn số cho sheet 1, 2, 3 của file Excel. Phần A (bài tập tài chính) giống nhau cho mọi người.
- Mọi con số trong đề là **giả định của đề bài**, trừ giá token và tỷ giá lấy từ sheet `9_Số tham khảo`. Ở cột "Nguồn / lý do" ghi `Đề bài 1`, `Đề bài 2` hoặc `Đề bài 3`. Đổi số có lý do (ghi lý do) được cộng điểm ở tiêu chí nguồn.
- Sheet 3: chỉ điền cột **Cơ sở**. Cột Lạc quan và Xấu giữ mặc định của file, hoặc tự đặt nếu có lý do. Hệ số doanh thu, hệ số chi phí AI và lãi suất chiết khấu giữ mặc định (1; 1; 15%).
- Câu hỏi riêng của đề: trả lời trong 5 câu quyết định (sheet 7) và trong 3 slide.

| Đề | Sản phẩm | 1 việc là gì | Khách trả tiền | Điểm cần chú ý |
|---|---|---|---|---|
| 1 | SốSạch: trợ lý đọc hoá đơn đầu vào cho văn phòng kế toán dịch vụ | 1 hoá đơn đầu vào được đọc, đối chiếu mã số thuế và nhập vào phần mềm kế toán | Văn phòng kế toán dịch vụ | Chi phí người kiểm tra lớn; văn phòng lớn thấy đắt |
| 2 | ChấmNhanh: trợ lý chấm bài viết tiếng Anh cho trung tâm ngoại ngữ | 1 bài viết tiếng Anh (250–300 từ) được chấm theo 4 tiêu chí và nhận xét | Trung tâm ngoại ngữ, bán qua đối tác phân phối | Mô hình đắt; chia doanh thu cho đối tác |
| 3 | ShopViết: trợ lý viết mô tả sản phẩm và trả lời đánh giá cho người bán trên sàn | 1 mô tả sản phẩm hoặc 1 câu trả lời đánh giá của khách mua | Người bán nhỏ trên sàn thương mại điện tử | Khách rời bỏ nhanh, chi phí có khách cao |

---

## Đề 1 · SốSạch

**Bối cảnh.** Văn phòng kế toán dịch vụ nhận ảnh và file hoá đơn đầu vào của khách (hộ kinh doanh, doanh nghiệp nhỏ), rồi cho nhân viên gõ lại vào phần mềm kế toán. SốSạch dùng AI đọc hoá đơn, đối chiếu mã số thuế và nhập vào phần mềm. Hoá đơn mờ, viết tay hoặc trên 20 triệu được chuyển cho kế toán viên kiểm tra. Ở bài định giá trước đó, nhóm đã chọn tính tiền theo lượt dùng, đóng thành gói tháng.

**Sheet 1 · Chi phí mỗi việc**

| Hạng mục | Giá trị | Ghi chú |
|---|---|---|
| Số lần gọi mô hình / việc | 2 | Đọc và trích xuất; tự kiểm tra chéo |
| Token đầu vào / lần gọi | 2.500 | Ảnh hoá đơn và hướng dẫn |
| Token đầu ra / lần gọi | 400 | |
| Mô hình | Claude Haiku 4.5: 1 USD vào, 5 USD ra mỗi triệu token | Sheet 9 |
| Tỷ giá | 26.170 đồng/USD | Sheet 9 |
| Gọi lại khi lỗi | 8% | |
| Hạ tầng / việc | 120 đồng | Lưu ảnh, kết nối phần mềm kế toán |
| Tỷ lệ cần người kiểm tra | 20% | Hoá đơn mờ, viết tay, trên 20 triệu |
| Phút kiểm tra / việc | 1,5 phút | |
| Chi phí kế toán viên kiểm tra | 50.000 đồng/giờ | |
| Đánh giá chất lượng / việc | 50 đồng | |
| Chi phí khác / việc | 30 đồng | Lưu chứng từ |

**Sheet 2 · Định giá**

| Mục | Giá trị |
|---|---|
| Khách trả từ ngân sách | Nhân sự: thay một phần nhân viên nhập liệu |
| Cách tính tiền | Kết hợp: phí cố định + phí vượt hạn mức |
| Phí cố định | 1.990.000 đồng/tháng, gồm 1.000 hoá đơn |
| Phí vượt hạn mức | 2.200 đồng/hoá đơn |
| Gói không giới hạn (để so sánh) | 1.990.000 đồng/tháng |
| Khách thường | 70% số khách, mỗi khách 800 hoá đơn/tháng (văn phòng nhỏ) |
| Khách dùng nhiều | 30% số khách, mỗi khách 4.000 hoá đơn/tháng (văn phòng lớn) |
| Lương người được thay (dòng 26) | 8.000.000 đồng/tháng: nhân viên nhập liệu |
| Tỷ lệ chia cho đối tác (dòng 27) | 0%: bán trực tiếp |

**Sheet 3 · Giả định, cột Cơ sở**

| Giả định | Cơ sở | Ghi chú |
|---|---|---|
| Khách mới tháng 1 | 12 văn phòng | |
| Tăng trưởng khách mới | 5%/tháng | |
| Tỷ lệ rời bỏ | 3%/tháng | Dữ liệu đã nối vào phần mềm kế toán, khó bỏ |
| Chi phí có một khách | 9.000.000 đồng | Bán trực tiếp: demo, tích hợp |
| Chi phí cố định | 200.000.000 đồng/tháng | Đội 6 người và văn phòng |
| Chi phí xây dựng ban đầu | 900.000.000 đồng | Gồm chi phí thử sai: 4 tháng đội và văn phòng (800 triệu); token chạy thử, kiểm thử trên 2.000 hoá đơn mẫu, rà soát pháp lý (100 triệu) |
| Tiền mặt sẵn có | 2.500.000.000 đồng | |

**Câu hỏi riêng của đề**
1. Trong chi phí mỗi việc, phần nào lớn hơn: tiền gọi AI hay người kiểm tra?
2. Văn phòng lớn trả bằng bao nhiêu phần trăm lương một nhân viên nhập liệu? Họ có lý do để bỏ đi không?
3. Kịch bản xấu có hết tiền không, tháng nào? Bạn quyết định Làm, Thử nghiệm nhỏ hay Dừng?

**Nâng cao (tuỳ chọn, ở nhà).** Hoá đơn không cần đọc ngay. Nếu gửi theo lô với giá giảm 50% (bảng giá Anthropic), chi phí mỗi việc và NPV đổi thế nào? Văn phòng lớn có xuống dưới 70% lương được không?

---

## Đề 2 · ChấmNhanh

**Bối cảnh.** Trung tâm ngoại ngữ giao bài viết hằng tuần, nhưng giáo viên mất khoảng 10 phút chấm và nhận xét một bài. ChấmNhanh dùng AI chấm theo 4 tiêu chí và viết nhận xét; bài sát ngưỡng điểm hoặc bị học viên khiếu nại được giáo viên chấm lại. ChấmNhanh không tự bán mà đi qua một công ty phân phối giải pháp giáo dục, chia cho đối tác 20% doanh thu. Trung tâm chấp nhận nhận kết quả trong 24 giờ.

**Sheet 1 · Chi phí mỗi việc**

| Hạng mục | Giá trị | Ghi chú |
|---|---|---|
| Số lần gọi mô hình / việc | 2 | Chấm điểm; viết nhận xét |
| Token đầu vào / lần gọi | 3.000 | Đề, bài viết, thang điểm, bài mẫu |
| Token đầu ra / lần gọi | 800 | |
| Mô hình | Claude Sonnet 5.5: 2 USD vào, 10 USD ra mỗi triệu token | Sheet 9 |
| Tỷ giá | 26.170 đồng/USD | Sheet 9 |
| Gọi lại khi lỗi | 5% | |
| Hạ tầng / việc | 80 đồng | |
| Tỷ lệ cần người kiểm tra | 10% | Bài sát ngưỡng điểm, bị khiếu nại |
| Phút kiểm tra / việc | 3 phút | |
| Chi phí giáo viên kiểm tra | 120.000 đồng/giờ | |
| Đánh giá chất lượng / việc | 150 đồng | Giáo viên chấm lại mẫu hằng tháng để hiệu chỉnh |
| Chi phí khác / việc | 20 đồng | |

**Sheet 2 · Định giá**

| Mục | Giá trị |
|---|---|
| Khách trả từ ngân sách | Nhân sự: giờ chấm bài của giáo viên |
| Cách tính tiền | Kết hợp: phí cố định + phí vượt hạn mức |
| Phí cố định | 3.900.000 đồng/tháng cho mỗi trung tâm, gồm 600 bài |
| Phí vượt hạn mức | 5.500 đồng/bài |
| Gói không giới hạn (để so sánh) | 3.900.000 đồng/tháng |
| Khách thường | 75% số khách, mỗi trung tâm 500 bài/tháng (trung tâm nhỏ) |
| Khách dùng nhiều | 25% số khách, mỗi trung tâm 2.500 bài/tháng (trung tâm lớn) |
| Lương người được thay (dòng 26) | 25.000.000 đồng/tháng: chi phí giáo viên chấm bài của một trung tâm |
| Tỷ lệ chia cho đối tác (dòng 27) | 20% |

**Sheet 3 · Giả định, cột Cơ sở**

| Giả định | Cơ sở | Ghi chú |
|---|---|---|
| Khách mới tháng 1 | 10 trung tâm | |
| Tăng trưởng khách mới | 5%/tháng | |
| Tỷ lệ rời bỏ | 4,5%/tháng | Trung tâm nhỏ đóng cửa, nghỉ hè |
| Chi phí có một khách | 7.000.000 đồng | Đào tạo giáo viên, triển khai, tiếp thị chung với đối tác |
| Chi phí cố định | 160.000.000 đồng/tháng | Đội 5 người và văn phòng |
| Chi phí xây dựng ban đầu | 600.000.000 đồng | Gồm chi phí thử sai: 3 tháng đội và văn phòng (480 triệu); giáo viên chấm mẫu 1.000 bài để đối chiếu, token chạy thử, kiểm thử (120 triệu) |
| Tiền mặt sẵn có | 3.000.000.000 đồng | |

**Câu hỏi riêng của đề**
1. Dùng mô hình đắt mà biên lợi nhuận gộp vẫn trên 70%: vì sao?
2. Sau khi chia 20% cho đối tác, biên còn bao nhiêu? Theo mốc biên sau chia (trên 50% ổn, 35–50% đáng lo) là ổn hay đáng lo? Đối tác đòi tối đa bao nhiêu thì vẫn đáng làm?
3. Nếu các trung tâm lớn bỏ đi thì dự án ra sao?

**Nâng cao (tuỳ chọn, ở nhà).** Trung tâm nhận kết quả trong 24 giờ. Thử: (a) gửi theo lô với cùng mô hình, giá giảm 50%; (b) đối tác đòi tăng tỷ lệ chia lên 30%. Mỗi trường hợp, NPV và biên sau chia đổi thế nào?

---

## Đề 3 · ShopViết

**Bối cảnh.** Người bán nhỏ trên sàn thương mại điện tử phải viết mô tả cho hàng trăm sản phẩm và trả lời đánh giá của khách mua mỗi ngày. ShopViết dùng AI viết mô tả theo giọng văn của gian hàng và soạn câu trả lời đánh giá; người bán chỉ bấm duyệt. Khách tìm đến qua quảng cáo mạng xã hội, trả theo tháng và dễ bỏ khi hết mùa bán hàng.

**Sheet 1 · Chi phí mỗi việc**

| Hạng mục | Giá trị | Ghi chú |
|---|---|---|
| Số lần gọi mô hình / việc | 1 | |
| Token đầu vào / lần gọi | 1.200 | Thông tin sản phẩm và giọng văn của gian hàng |
| Token đầu ra / lần gọi | 400 | |
| Mô hình | OpenAI GPT-6 Luna: 0,1 USD vào, 0,5 USD ra mỗi triệu token | Sheet 9 |
| Tỷ giá | 26.170 đồng/USD | Sheet 9 |
| Gọi lại khi lỗi | 5% | |
| Hạ tầng / việc | 20 đồng | |
| Tỷ lệ cần người kiểm tra | 2% | Chỉ khi người bán báo lỗi |
| Phút kiểm tra / việc | 1 phút | |
| Chi phí nhân viên kiểm tra | 40.000 đồng/giờ | |
| Đánh giá chất lượng / việc | 5 đồng | |
| Chi phí khác / việc | 5 đồng | |

**Sheet 2 · Định giá**

| Mục | Giá trị |
|---|---|
| Khách trả từ ngân sách | Phần mềm: người bán tự trả, ngân sách nhỏ |
| Cách tính tiền | Kết hợp: phí cố định + phí vượt hạn mức |
| Phí cố định | 99.000 đồng/tháng, gồm 300 việc |
| Phí vượt hạn mức | 300 đồng/việc |
| Gói không giới hạn (để so sánh) | 99.000 đồng/tháng |
| Khách thường | 85% số khách, mỗi khách 120 việc/tháng |
| Khách dùng nhiều | 15% số khách, mỗi khách 1.200 việc/tháng |
| Lương người được thay (dòng 26) | 3.000.000 đồng/tháng: cộng tác viên viết nội dung bán thời gian |
| Tỷ lệ chia cho đối tác (dòng 27) | 0%: bán trực tiếp |

**Sheet 3 · Giả định, cột Cơ sở**

| Giả định | Cơ sở | Ghi chú |
|---|---|---|
| Khách mới tháng 1 | 300 người bán | |
| Tăng trưởng khách mới | 8%/tháng | |
| Tỷ lệ rời bỏ | 15%/tháng | Người bán nhỏ, trả theo tháng, bỏ khi hết mùa |
| Chi phí có một khách | 700.000 đồng | Quảng cáo mạng xã hội |
| Chi phí cố định | 120.000.000 đồng/tháng | Đội 4 người và văn phòng |
| Chi phí xây dựng ban đầu | 400.000.000 đồng | Gồm chi phí thử sai: 3 tháng đội và văn phòng (360 triệu); token chạy thử, kiểm thử, dữ liệu mẫu (40 triệu) |
| Tiền mặt sẵn có | 1.500.000.000 đồng | |

**Câu hỏi riêng của đề**
1. Chi phí AI mỗi việc chỉ vài chục đồng. Vậy đây có phải sản phẩm tốt không?
2. LTV ÷ CAC là bao nhiêu? Khách ở lại trung bình bao lâu?
3. Biến nào nguy hiểm nhất? Vì sao bán thêm khách lại không cứu được dự án?

**Nâng cao (tuỳ chọn, ở nhà).** Thử hai hướng: (a) bán kèm qua sàn, chi phí có một khách còn 350 nghìn; (b) bán gói năm, tỷ lệ rời bỏ còn 8%/tháng. Hướng nào cứu được dự án?

---

**Đáp số không có trong repo.** Giảng viên và TA chữa bài trên lớp. So số với bạn cùng nhóm bằng `python3 scripts/tom_tat.py`: cùng đề mà khác số thì có người nhập sai đơn vị.
