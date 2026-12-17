1. Hàng đợi dùng danh sách liên kết (LinkedQueue)
- enqueue(): O(1), thêm máy vào cuối hàng thông qua tail, không cần duyệt danh sách.
- dequeue(): O(1), lấy máy ở đầu hàng bằng head và cập nhật head sang node tiếp theo.
- peek(): O(1), lấy mã máy ở đầu hàng.
- size(): O(1), lấy số lượng máy từ biến _size.
- roi_hang(): O(n), phải duyệt từng node để tìm máy cần xóa. Khi tìm thấy chỉ cần thay đổi liên kết giữa các node.
Nhận xét: Dùng danh sách liên kết giúp thêm và xóa máy ở đầu, cuối nhanh hơn vì không cần dịch chuyển các phần tử như danh sách Python.
2. Dùng 2 ngăn xếp để hoàn tác và làm lại (Undo/Redo)
- push(): O(1), thêm thao tác vào đỉnh ngăn xếp.
- pop(): O(1), lấy thao tác gần nhất ra khỏi ngăn xếp.
- peek(): O(1), xem thao tác ở đỉnh mà không xóa.
- undo(): O(1) nếu thao tác được lưu và khôi phục trong O(1).
- redo(): O(1) nếu thao tác được lưu và thực hiện lại trong O(1).