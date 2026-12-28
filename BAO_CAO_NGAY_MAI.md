# Chuẩn bị báo cáo CourseGraph

## Nhận định nhanh

Đồ án có câu chuyện và phần kỹ thuật khá chắc: biểu diễn môn tiên quyết bằng đồ thị có hướng, có 6 loại nút nghiệp vụ, 12 loại quan hệ, 210 nút và 1.568 cạnh sau chuẩn hóa. Ứng dụng còn có tìm kiếm, đồ thị, gợi ý môn, phân quyền, nhập xuất và quy trình sao lưu/khôi phục. Điểm nên tập trung trước buổi báo cáo là làm cho nội dung báo cáo khớp với minh chứng có thể mở ra ngay.

## Việc cần chốt trước khi nộp hoặc trình bày

1. **Bloom:** tài liệu dự án ghi Bloom chưa được xác nhận chạy trực tiếp. Hãy mở Bloom trên một database local do Neo4j Desktop quản lý và thử Search, Expand, Filter, Perspective. Nếu chưa chạy được, nói rõ đây là phần tìm hiểu/kịch bản dự kiến; phân biệt Bloom với đồ thị web dùng vis-network. Không khẳng định đã trình diễn Bloom nếu chưa có ảnh hoặc lần chạy thực tế.
2. **Mức đóng góp nhóm:** báo cáo đang ghi cả ba thành viên 100%. Tài liệu checklist trong repo yêu cầu chỉ ghi mức đóng góp có căn cứ. Chốt lại với hai bạn và sửa công việc/tỷ lệ nếu cần.
3. **Minh chứng:** báo cáo viện dẫn `evidence/*.json`, ảnh, manifest và bản dump, nhưng các thư mục đó không có trong checkout CourseGraph mình đã rà soát. Mang đúng thư mục minh chứng từ máy làm việc; kiểm tra mỗi con số trong báo cáo có tệp hoặc màn hình đối chiếu.
4. **Trạng thái triển khai:** báo cáo ghi đã kiểm tra Render/Aura ở mốc commit `5292296`; checklist demo trong repo nói Docker build/runtime chưa được xác nhận trong môi trường đó. Xác định đúng phần nào đã chạy thật, kiểm tra URL và readiness trước khi tuyên bố.
5. **DOCX:** cập nhật mục lục, danh mục hình/bảng và các trường số trang trong Word trước khi xuất PDF. Trích xuất nội dung ở đây không xác nhận được cách các trường đó hiển thị trên trang.

## Dàn ý nói trong 5–7 phút

1. **Bài toán:** danh sách môn không thể hiện thuận tiện chuỗi tiên quyết và môn phụ thuộc.
2. **Mô hình:** `(A:MonHoc)-[:TIEN_QUYET_CHO]->(B:MonHoc)` nghĩa là phải hoàn thành A trước B. Dữ liệu có 210 nút và 1.568 cạnh sau khi loại dòng trùng; 6 nhãn nghiệp vụ và 12 loại quan hệ.
3. **Truy vấn/khám phá:** dùng MH005 làm ví dụ: ba môn phụ thuộc trực tiếp là MH006, MH013, MH016. Dùng Neo4j Browser để chạy Cypher và đối chiếu; chỉ trình diễn Bloom nếu đã xác nhận Bloom trên máy.
4. **Ứng dụng:** giới thiệu tra cứu, xem đồ thị, gợi ý môn đủ/chưa đủ điều kiện, và vai trò ADMIN/VIEWER. Nêu rõ đồ thị giới hạn độ sâu là giới hạn hiển thị, không phải giới hạn logic kiểm tra tiên quyết.
5. **Toàn vẹn dữ liệu:** trước khi thêm `A → B`, kiểm tra đã có đường `B → A` chưa; khóa chung cho các thao tác ghi để hai yêu cầu ngược chiều đồng thời không cùng tạo chu trình.
6. **Giới hạn:** `DA_HOC` được xem là đã hoàn thành đạt theo quy ước demo; nguồn không có điểm, thời điểm học hoặc dữ liệu công nhận tương đương. 78 cặp đã học thiếu tiên quyết được giữ lại và cảnh báo, không tự suy diễn là dữ liệu sai.

## Câu hỏi dễ gặp

- **Vì sao dùng đồ thị thay vì quan hệ?** Quan hệ vẫn biểu diễn được bằng bảng nối; đồ thị làm cho việc đi theo nhiều cấp quan hệ trực tiếp, phù hợp câu hỏi của đề tài. Không kết luận đồ thị luôn nhanh hơn nếu chưa có benchmark so sánh công bằng.
- **Làm sao tránh chu trình?** Với cạnh định thêm `A → B`, kiểm tra có đường từ B về A hay không. Nếu có thì từ chối; các lần ghi được tuần tự hóa quanh kiểm tra và cập nhật.
- **78 bản ghi thiếu tiên quyết có phải lỗi?** Chưa thể kết luận. CSV không có điểm, thời gian học, miễn trừ hoặc tương đương môn. Đồ án giữ dữ liệu và đưa cảnh báo thay vì tự sửa lịch sử.
- **Gợi ý kiểm tra gì?** Tất cả tiên quyết trực tiếp và gián tiếp; loại môn đã học/đang học; có thể lọc thêm chương trình và học kỳ mở môn.
- **`DANG_KY` khác `MO_DANG_KY` thế nào?** `DANG_KY` nối sinh viên với học kỳ; `MO_DANG_KY` nối học kỳ với môn được mở. Không diễn giải `DANG_KY` thành đăng ký một môn.
- **Bloom, Browser và CourseGraph khác nhau ra sao?** Neo4j là database; Browser chạy Cypher; Bloom giúp khám phá đồ thị trực quan; CourseGraph là ứng dụng nghiệp vụ có API, phân quyền và quy trình quản lý.
- **Dữ liệu nguồn vì sao nhiều hơn dữ liệu sau chuẩn hóa?** 220 dòng thực thể giảm còn 210 nút do 10 dòng học kỳ trùng; 2.368 dòng quan hệ giảm còn 1.568 cạnh do 800 dòng trùng.

## Checklist ngay trước giờ

- Mở bản chạy local, đăng nhập, kiểm tra `/api/health/ready`, tìm MH005 và mở một màn hình gợi ý.
- Chuẩn bị sẵn tài khoản ADMIN/VIEWER, CSV, truy vấn Cypher, ảnh minh chứng và bản trình bày ở máy; không đưa `.env`, mật khẩu hoặc dump nhạy cảm lên màn hình.
- Nếu demo ghi dữ liệu, dùng bản ghi thử có mã riêng và xóa sau đó. Không thử restore trên database chính.
- Mở đúng database trước khi vào Bloom/Browser. Nếu Bloom chưa sẵn sàng, chuyển sang Browser và nói đúng phạm vi đã xác minh.
- Chốt phần trình bày và tỷ lệ đóng góp với các thành viên; chuẩn bị bản PDF và bản trình bày chạy offline.
