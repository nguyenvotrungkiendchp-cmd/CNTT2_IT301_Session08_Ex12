# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ
## 1. Input / Output
| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| `add_song(code, title, artist)` | `code` `title` `artist` là chuỗi `str` | chuỗi thông báo đã thêm bài mới theo chuẩn `MÃ_BÀI - TÊN_BÀI - CA_SĨ` | xóa khoảng trắng hai đầu chuyển mã bài thành chữ hoa và tên ca sĩ thành viết hoa chữ cái đầu mỗi từ thêm bình thường sau khi xóa hết danh sách |
| `count_by_artist(artist)` | `artist` là chuỗi `str` | số nguyên `int` là số bài của ca sĩ đó | chuẩn hóa tên ca sĩ không phân biệt hoa thường hay khoảng trắng thừa và trả về `0` nếu không có bài nào hoặc danh sách trống |
| `remove_by_artist(artist)` | `artist` là chuỗi `str` | chuỗi thông báo đã bỏ bao nhiêu bài kèm tên ca sĩ đã chuẩn hóa | chuẩn hóa tên ca sĩ bỏ đúng khi bài nằm liền nhau ở đầu ở cuối hoặc cả danh sách nếu không có bài nào hay danh sách trống thì trả về thông báo không có bài nào |
| `to_lines()` | không có tham số | `list` các chuỗi đánh số từ `1` theo đúng thứ tự danh sách | khi danh sách trống hoặc vừa bị bỏ hết bài thì trả về `list` có một dòng thông báo danh sách phát đang trống |
## 2. Giải pháp cho remove_by_artist
- Node cần giữ khi duyệt: giữ node đứng trước là `prev` và node đang xét là `current` để khi gỡ `current` thì nối `prev` sang node sau `current`
- Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao?: `prev` đứng yên không bước tiếp còn `current` chuyển sang node kế tiếp vì node mới nằm ngay sau `prev` chưa được kiểm tra nên nếu bước `prev` lên sẽ bỏ sót bài cùng ca sĩ đứng liền sau
- Cách xử lý các bài ở đầu danh sách: dùng vòng lặp kiểm tra `head` chừng nào `head` còn khác `None` và thuộc ca sĩ cần bỏ thì dịch `head` sang node kế tiếp rồi giảm `size` và tăng biến đếm
- Nơi xác định lại `tail`: nếu sau khi xử lý đầu danh sách mà `head` là `None` thì gán `tail` bằng `None` ngược lại sau khi duyệt xong phần còn lại thì gán `tail` bằng `prev` vì `prev` chính là node cuối cùng còn giữ lại
## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài
| Bước | Con trỏ duyệt đang ở | Node đang xét | Gỡ hay giữ | Danh sách sau bước này |
| 1 | `head` | `ZM001` (Hoàng Lan) | gỡ ở đầu rồi dịch `head` sang `ZM002` | `ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM006` |
| 2 | `head` | `ZM002` (Hoàng Lan) | gỡ ở đầu rồi dịch `head` sang `ZM003` | `ZM003 -> ZM004 -> ZM005 -> ZM006` |
| 3 | `prev` ở `ZM003` và `current` ở `ZM004` | `ZM004` (Hoàng Lan) | gỡ bằng cách nối `ZM003` sang `ZM005` giữ `prev` ở `ZM003` và đưa `current` sang `ZM005` | `ZM003 -> ZM005 -> ZM006` |
| 4 | `prev` ở `ZM003` và `current` ở `ZM005` | `ZM005` (Thu An) | giữ lại rồi dời `prev` sang `ZM005` và `current` sang `ZM006` | `ZM003 -> ZM005 -> ZM006` |
| 5 | `prev` ở `ZM005` và `current` ở `ZM006` | `ZM006` (Thu An) | giữ lại rồi dời `prev` sang `ZM006` và `current` sang `None` rồi gán `tail` bằng `ZM006` | `ZM003 -> ZM005 -> ZM006` |
## 4. Mã giả của remove_by_artist
```text
chuẩn hóa tên ca sĩ cần bỏ và đặt biến đếm removed bằng 0
khi head khác None và tên ca sĩ ở head bằng tên cần bỏ
    dịch head sang node kế tiếp
    giảm size đi 1 và tăng removed lên 1
nếu head là None
    gán tail bằng None
ngược lại
    đặt prev bằng head và current bằng node kế tiếp của head
    khi current khác None
        nếu tên ca sĩ ở current bằng tên cần bỏ
            nối next của prev sang node kế tiếp của current
            chuyển current sang node kế tiếp và giữ nguyên prev
            giảm size đi 1 và tăng removed lên 1
        ngược lại
            dời prev sang current và chuyển current sang node kế tiếp
    gán tail bằng prev
nếu removed bằng 0 thì trả về thông báo không có bài nào ngược lại trả về thông báo đã bỏ removed bài
```
## 5. Big-O thời gian (n là số bài)
| Chức năng | Big-O | Lý do |
| `add_song` | `O(1)` | có sẵn con trỏ `tail` nên chỉ nối thẳng node mới vào cuối danh sách |
| `count_by_artist` | `O(n)` | phải duyệt từ `head` đến cuối qua toàn bộ `n` node để đếm |
| `remove_by_artist` | `O(n)` | chỉ duyệt một lượt từ đầu đến cuối qua `n` node để gỡ các bài phù hợp |
| `to_lines` | `O(n)` | phải duyệt lần lượt qua cả `n` node để tạo từng dòng hiển thị |
Cách "tìm và bỏ một bài" lặp lại nhiều lần tốn `O(n^2)` trong trường hợp xấu nhất vì nếu cả `n` bài đều thuộc ca sĩ cần bỏ thì mỗi lần tìm và bỏ lại phải duyệt lại từ đầu danh sách mất `O(n)` và lặp lại tới `n` lần
