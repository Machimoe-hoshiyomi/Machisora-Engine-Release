# Machisora Engine

**[English](README.md) · Tiếng Việt** · [Trang chủ](https://machisora-account-web.onrender.com/) · [Các bản phát hành](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases) · [Báo lỗi](https://forms.gle/arzF1DTwA8Aimizh8)

Machisora là trợ lý AI của **Caeloria Studio** cho Windows và Android. Trên máy tính, bạn có thể mở ứng dụng, hỏi về tài liệu hoặc xem lại mã C#. Trên điện thoại, bạn có thể quét ảnh, kiểm tra phần chữ nhận dạng được và hỏi ngay trong cuộc trò chuyện.

## Tải bản chính thức

| Nền tảng | Gói cài đặt | Chuẩn bị |
| --- | --- | --- |
| Windows x64 | [Machisora-Engine-Setup.exe · v1.0.4](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases/download/v1.0.4/Machisora-Engine-Setup.exe) | Nếu dùng AI Local tích hợp, lần đầu cần tải thêm model khoảng 2,5 GB và bộ chạy CPU hoặc CUDA. |
| Android 8.0 trở lên | [app-release.apk · v1.0.3](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases/download/v1.0.4/app-release.apk) | APK có sẵn Local Light và các model nhận dạng chữ. Cần đủ dung lượng cài đặt và RAM trống khi sử dụng. |

[Đợt phát hành v1.0.4](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases/tag/v1.0.4) cập nhật ứng dụng Windows. APK đi kèm giống hệt bản Android 1.0.3. Nếu đã dùng Android 1.0.3, bạn không cần cài lại. Hai ứng dụng đều có giao diện tiếng Việt và tiếng Anh, hỗ trợ dùng thử ở chế độ khách.

## Có gì mới trong v1.0.4

### Windows (v1.0.4)

- Chọn trực tiếp tệp từ máy tính, xem nguồn bên cạnh cuộc trò chuyện và hỏi về ảnh PNG, JPG hoặc PDF quét. Khi có trích dẫn, bạn có thể dò lại dòng hoặc trang chứa câu trả lời.
- Assistant giữ dữ kiện vừa đính chính trong từng chat và phân biệt yêu cầu đổi chủ đề với yêu cầu viết lại câu trước. Dùng `/memory clear` để xóa bộ nhớ tạm của chat hiện tại mà vẫn giữ lịch sử hiển thị.
- Giao diện mới gom Assistant, Docs và Coding vào cửa sổ chính. Nhấn Enter để gửi hoặc Shift+Enter để xuống dòng.

### Android (v1.0.3)

- Giữ nguyên gói Android với Local Light, thư viện OCR và chức năng đính kèm văn bản nhận dạng từ ảnh hoặc PDF vào chat.

## Windows

Mở bộ cài, khởi động Machisora rồi bấm quả cầu nổi (Orb) để dùng khung chat nhỏ hoặc mở cửa sổ chính. Chọn **Cài AI Local** để dùng Qwen3 4B Instruct 2507. Nếu đã chạy model trên máy bằng LM Studio, bạn có thể chọn LM Studio trong cài đặt AI.

| Khu vực | Thao tác đầu tiên | Kết quả mong đợi |
| --- | --- | --- |
| Assistant | Nhập `open notepad`. Nếu danh sách ứng dụng chưa cập nhật, nhập `refresh apps`. | Machisora mở ứng dụng hoặc đề nghị chọn khi có nhiều kết quả. |
| Docs | Cấp quyền tìm và đọc cho thư mục. Chọn **Chọn tài liệu** hoặc tìm theo tên, mở tệp rồi hỏi “Buổi họp bắt đầu lúc nào?”. | Machisora dùng nguồn vừa mở để tóm tắt hoặc trả lời câu hỏi tiếp theo. |
| Coding | Chọn thư mục làm việc, một tệp `.cs` chính và tối đa hai tệp hỗ trợ. | Hỏi về đoạn mã đã chọn hoặc để trống ô nhập để chạy **Explain**, **Analyze** hay **Suggest**. |

**Đọc tài liệu.** Docs hỗ trợ TXT, Markdown, DOCX, PDF, PNG và JPEG. Với PDF, Machisora ưu tiên lớp chữ và có thể nhận dạng tối đa 20 trang thiếu văn bản trong một lượt. Hãy kiểm tra cảnh báo trang bị bỏ qua. Nhập `docs ask Mã hóa đơn là gì?` để yêu cầu tra cứu trên tài liệu đang mở. Nếu còn dùng Windows 1.0.3, hãy nâng cấp để đọc ảnh và trang quét.

**Xem mã nguồn.** Coding dùng Roslyn để phân tích mã C# trong phạm vi đã chọn. Máy chạy tính năng này cần .NET 10. Machisora không tự sửa tệp hay chạy chương trình của bạn. Hãy kiểm tra lại đề xuất trong dự án thực tế.

Thanh bên cho phép tìm lại cuộc trò chuyện và xuất ra Markdown. Nếu dùng chế độ khách, hãy xuất những cuộc trò chuyện cần giữ trước khi thoát.

## Android

1. Mở **Assistant** để chat bằng Local Light (Qwen2.5 0.5B Instruct). Mở thanh bên để quay lại cuộc trò chuyện cũ.
2. Trong **OCR**, chọn ảnh hoặc mở PDF từ 1 đến 20 trang. Cắt hoặc xoay ảnh nếu cần, rồi quét.
3. So sánh văn bản với ảnh gốc. Kiểm tra kỹ mã, số tiền, ngày tháng và các dòng trong bảng. Bạn có thể sửa và sao chép văn bản. Đăng nhập để lưu tài liệu rồi mở lại trong thư viện OCR.
4. Đính kèm bản chữ vào chat. Thử hỏi “Mã hóa đơn là gì?” hoặc “Tóm tắt ba ý chính”. Ứng dụng tìm đoạn liên quan trong tài liệu để trả lời. Đối với tài liệu dài, model chỉ nhận phần trích phù hợp với ngữ cảnh.

Nếu ảnh chỉ có dòng `Invoice No. A-1029`, bạn có thể kiểm tra mã `A-1029`. Riêng dòng này chưa cho biết hóa đơn tính tiền gì hoặc tổng tiền bao nhiêu.

## Dữ liệu và tài khoản

- **Chạy trên máy.** Sau khi chuẩn bị model, chat Local có thể hoạt động ngoại tuyến. Nhận dạng chữ và tra cứu tài liệu OCR chạy ngay trên thiết bị. Tải gói, đăng nhập, đồng bộ và kiểm tra cập nhật cần mạng.
- **Quyền trên Windows.** Quyền tìm tên tệp, đọc nội dung và cho phép gửi nội dung lên Cloud được quản lý riêng. Chỉ cấp quyền cho các thư mục cần dùng.
- **Khách và tài khoản.** Lịch sử khách trên Windows kết thúc khi thoát hẳn ứng dụng. Đăng nhập để dùng dữ liệu riêng theo tài khoản. Trong cài đặt đồng bộ, bạn có thể chọn chat và tài liệu OCR kèm ảnh từng trang. Khi bật đồng bộ, dữ liệu được chọn sẽ được gửi đến dịch vụ tài khoản. Dữ liệu khách, model và quyền thư mục không được đồng bộ.

## Cập nhật và xử lý sự cố

Từ v1.0.3, mở **Có gì mới** để kiểm tra cập nhật và chọn thời điểm cài. Nếu ứng dụng chưa báo có phiên bản mới, bạn có thể tải trực tiếp ở đầu trang. Windows kiểm tra mã SHA-256 và phiên bản bộ cài. Android kiểm tra gói APK và chữ ký. Nếu đang ở bản cũ hơn, tải bộ cài tương ứng ở đầu trang để nâng cấp lần đầu.

| Hiện tượng | Cách kiểm tra |
| --- | --- |
| Windows yêu cầu cài AI Local | Mở cài đặt AI, kiểm tra nguồn model và tiến độ tải. Nếu dùng LM Studio, kiểm tra máy chủ cục bộ và model đã nạp. |
| Docs chưa tìm thấy tệp | Kiểm tra thư mục đã cấp quyền, tên và định dạng tệp. Khi đổi tài liệu, chọn và đọc lại trước khi hỏi. |
| OCR đọc sai hoặc thiếu chữ | Dùng ảnh rõ, thẳng và đủ sáng. Đối chiếu kết quả với trang gốc trước khi dùng số liệu. |
| Android báo thiếu bộ nhớ | Đóng ứng dụng đang chiếm RAM, thử ảnh nhỏ hơn hoặc PDF ít trang hơn. |

Khi [gửi báo lỗi](https://forms.gle/arzF1DTwA8Aimizh8), hãy ghi nền tảng, phiên bản, chế độ AI, các bước thực hiện, kết quả mong đợi và kết quả thực tế. Che thông tin cá nhân, mã truy cập và nội dung tài liệu riêng tư trong ảnh chụp.

## Caeloria Studio

Machisora khởi đầu từ một đồ án kỹ thuật phần mềm ở đại học và hiện được nhóm phát triển độc lập.

| Thành viên | Phụ trách |
| --- | --- |
| Machan | Trưởng nhóm, kiến trúc, phát triển chính và UI/UX |
| Nghia6767 | UI/UX |
| Schmidley | Đánh giá AI, kiểm thử và phần cứng |
| Winter | Vận hành, hậu cần và kiểm thử |
