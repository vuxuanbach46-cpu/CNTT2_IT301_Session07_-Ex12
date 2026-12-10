# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output |

**Quy tắc chuẩn hóa dữ liệu:**

- Mã bài: `code.strip().upper()`.
- Tên bài: `title.strip()`.
- Tên ca sĩ: `artist.strip().title()`.

Tên ca sĩ nằm ở phần thứ ba khi tách chuỗi bằng `" - "`:

`current.value.split(" - ", 2)[2]`

---

## 2. Giải pháp cho remove_by_artist

- **Node cần giữ khi duyệt:**

  Sử dụng hai con trỏ:
  - `current`: Node đang được kiểm tra.
  - `previous`: Node đứng trước `current` và được giữ lại trong danh sách.

  Ngoài ra, sử dụng `next_node` để lưu node tiếp theo trước khi thay đổi liên kết, tránh mất phần còn lại của danh sách.

- **Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao?**

  Có, `current` chuyển sang `next_node`, nhưng `previous` không thay đổi.

  Lý do: Node tiếp theo có thể cũng thuộc ca sĩ cần xóa. Nếu cập nhật `previous = current` sau khi xóa thì `previous` sẽ trỏ vào node đã bị xóa, khiến việc nối các node bị sai hoặc bỏ sót những bài hát đứng liền nhau.

  Nếu node hiện tại không cần xóa thì cập nhật cả hai:

  ```python
  previous = current
  current = next_node
  ```

- **Cách xử lý các bài ở đầu danh sách:**

  Ban đầu `previous = None`.

  Nếu node đầu tiên cần xóa, thực hiện:

  ```python
  self.head = next_node
  ```

  Không cần cập nhật `previous` vì node mới ở đầu vẫn chưa được kiểm tra.

  Cách này xử lý được cả trường hợp có nhiều bài của cùng một ca sĩ đứng liên tiếp ở đầu danh sách.

- **Nơi xác định lại `tail`:**

  Trong vòng lặp, nếu node đang xóa chính là `tail` thì cập nhật:

  ```python
  self.tail = previous
  ```

  Sau khi duyệt xong:
  - Nếu `head is None` thì gán `tail = None`.
  - Nếu danh sách còn node thì đảm bảo `tail.next = None`.

  Mỗi khi xóa một node phải giảm `size` đi 1.

---

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

**Danh sách ban đầu:**

```text
ZM001 - Bình minh trên phố - Hoàng Lan
ZM002 - Mưa đêm - Hoàng Lan
ZM003 - Đường về nhà - Minh Khôi
ZM004 - Phố cũ - Hoàng Lan
ZM005 - Gió qua thềm - Thu An
ZM006 - Ngày nắng - Thu An
```

Tên ca sĩ cần xóa: `Hoàng Lan`.

| Bước | Con trỏ duyệt đang ở                  | Node đang xét     | Gỡ hay giữ                         | Danh sách sau bước này                    |
| ---- | ------------------------------------- | ----------------- | ---------------------------------- | ----------------------------------------- |
| 1    | `current = ZM001`, `previous = None`  | ZM001 - Hoàng Lan | Gỡ. Cập nhật `head = ZM002`.       | ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM006 |
| 2    | `current = ZM002`, `previous = None`  | ZM002 - Hoàng Lan | Gỡ. Cập nhật `head = ZM003`.       | ZM003 -> ZM004 -> ZM005 -> ZM006          |
| 3    | `current = ZM003`, `previous = None`  | ZM003 - Minh Khôi | Giữ. Cập nhật `previous = ZM003`.  | ZM003 -> ZM004 -> ZM005 -> ZM006          |
| 4    | `current = ZM004`, `previous = ZM003` | ZM004 - Hoàng Lan | Gỡ. Cập nhật `ZM003.next = ZM005`. | ZM003 -> ZM005 -> ZM006                   |
| 5    | `current = ZM005`, `previous = ZM003` | ZM005 - Thu An    | Giữ. Cập nhật `previous = ZM005`.  | ZM003 -> ZM005 -> ZM006                   |
| 6    | `current = ZM006`, `previous = ZM005` | ZM006 - Thu An    | Giữ. Cập nhật `previous = ZM006`.  | ZM003 -> ZM005 -> ZM006                   |

**Kết quả sau khi xóa:**

```text
ZM003 - Đường về nhà - Minh Khôi
ZM005 - Gió qua thềm - Thu An
ZM006 - Ngày nắng - Thu An
```

Thông tin danh sách sau khi xóa:

- `head`: ZM003.
- `tail`: ZM006.
- `size`: 3.
- `tail.next`: None.
- Số bài đã xóa: 3.

Thứ tự các bài hát còn lại được giữ nguyên.

---

## 4. Mã giả của remove_by_artist

```text
REMOVE_BY_ARTIST(artist):

    1. Chuẩn hóa tên ca sĩ:
       artist = artist.strip().title()

    2. Khởi tạo:
       previous = None
       current = head
       removed_count = 0

    3. Lặp khi current khác None:

       next_node = current.next

       Lấy tên ca sĩ của current.

       NẾU tên ca sĩ của current trùng artist:

           NẾU previous == None:
               head = next_node
           NGƯỢC LẠI:
               previous.next = next_node

           NẾU current == tail:
               tail = previous

           size = size - 1
           removed_count = removed_count + 1

           current = next_node

           Không cập nhật previous.

       NGƯỢC LẠI:

           previous = current
           current = next_node

    4. Sau khi kết thúc vòng lặp:

       NẾU head == None:
           tail = None
       NGƯỢC LẠI:
           tail.next = None

    5. Trả về thông báo:

       NẾU removed_count == 0:
           RETURN "Không có bài nào của artist."

       RETURN "Đã bỏ removed_count bài của artist."
```

**Ý tưởng chính:** Duyệt danh sách đúng một lần. Node cần xóa được bỏ trực tiếp bằng cách thay đổi liên kết giữa các node. Không tạo danh sách liên kết mới và không sử dụng list Python để lưu các bài hát được giữ lại.

---

## 5. Big-O thời gian (n là số bài)

| Chức năng          | Big-O | Lý do                                                                                                    |
| ------------------ | ----- | -------------------------------------------------------------------------------------------------------- |
| `add_song`         | O(1)  | Có sẵn con trỏ `tail`, chỉ cần nối node mới vào cuối và cập nhật `tail`. Không cần duyệt danh sách.      |
| `count_by_artist`  | O(n)  | Phải duyệt danh sách để kiểm tra từng node và đếm số bài của ca sĩ.                                      |
| `remove_by_artist` | O(n)  | Duyệt danh sách đúng một lần. Mỗi node chỉ được kiểm tra một lần và thao tác thay đổi liên kết mất O(1). |
| `to_lines`         | O(n)  | Phải duyệt qua toàn bộ n node để tạo danh sách các dòng hiển thị.                                        |

### Cách "tìm và bỏ một bài" lặp lại nhiều lần

Cách "tìm và bỏ một bài" lặp lại nhiều lần có thể tốn **O(n²)** trong trường hợp xấu nhất, vì:

- Mỗi lần tìm một bài có thể phải duyệt tối đa n node, mất O(n).
- Nếu phải tìm và xóa n bài riêng biệt thì tổng chi phí là:

  `O(n) + O(n) + ... + O(n) = O(n²)`

Trong khi đó, sử dụng `remove_by_artist()` chỉ cần duyệt danh sách một lần nên tổng thời gian là **O(n)**.

### Kết luận

Giải pháp sử dụng danh sách liên kết đơn với ba thuộc tính `head`, `tail`, `size` giúp:

- Thêm bài vào cuối trong O(1).
- Xóa tất cả bài của một ca sĩ trong O(n).
- Giữ nguyên thứ tự các bài hát còn lại.
- Không bỏ sót các bài hát đứng liền nhau.
- Cập nhật chính xác `head`, `tail`, `size`.
- Xử lý được trường hợp danh sách rỗng hoặc xóa toàn bộ danh sách.
