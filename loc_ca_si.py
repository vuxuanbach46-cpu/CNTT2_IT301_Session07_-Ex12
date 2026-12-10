"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát bằng danh sách liên kết đơn."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None 
        self.tail = None 
        self.size = 0  

    @staticmethod
    def normalize_artist(artist):
        """Chuẩn hóa tên ca sĩ: bỏ khoảng trắng và viết hoa chữ cái đầu."""
        return artist.strip().title()

    def add_song(self, code, title, artist):
        """Thêm một bài hát vào cuối danh sách trong O(1)."""

        # Chuẩn hóa dữ liệu đầu vào
        code = code.strip().upper()
        title = title.strip()
        artist = self.normalize_artist(artist)

        # Ghép thông tin bài hát thành một chuỗi
        song = f"{code} - {title} - {artist}"

        # Tạo node mới chứa thông tin bài hát
        new_node = Node(song)

        # Trường hợp danh sách đang rỗng
        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            # Nối node mới vào sau node cuối hiện tại
            self.tail.next = new_node

            # Cập nhật tail thành node mới
            self.tail = new_node

        # Tăng số lượng bài hát
        self.size += 1

        return f"Đã thêm: {song}"

    def count_by_artist(self, artist):
        """Đếm số bài hát của một ca sĩ trong O(n)."""

        # Chuẩn hóa tên ca sĩ cần tìm
        artist = self.normalize_artist(artist)

        count = 0

        # Bắt đầu duyệt từ node đầu tiên
        current = self.head

        while current is not None:

            # Lấy tên ca sĩ từ phần thứ ba của chuỗi
            song_artist = current.value.split(" - ", 2)[2]

            # Nếu đúng ca sĩ cần tìm thì tăng biến đếm
            if song_artist == artist:
                count += 1

            # Chuyển sang node tiếp theo
            current = current.next

        return count

    def remove_by_artist(self, artist):
        """Xóa tất cả bài hát của một ca sĩ trong một lần duyệt O(n)."""

        # Chuẩn hóa tên ca sĩ cần xóa
        artist = self.normalize_artist(artist)

        # previous: node đứng trước current và được giữ lại
        previous = None

        # current: node đang được kiểm tra
        current = self.head

        # Đếm số bài hát đã xóa
        removed_count = 0

        while current is not None:

            # Lưu node tiếp theo trước khi thay đổi liên kết
            # Tránh mất phần còn lại của danh sách khi xóa current
            next_node = current.next

            # Lấy tên ca sĩ của bài hát hiện tại
            song_artist = current.value.split(" - ", 2)[2]

            if song_artist == artist:

                #  Node cần xóa nằm ở đầu danh sách
                if previous is None:

                    # Bỏ node đầu, chuyển head sang node kế tiếp
                    self.head = next_node

                else:
                    #  Node cần xóa nằm giữa hoặc cuối

                    # Cho node trước current nối trực tiếp với node sau current
                    previous.next = next_node

                # Nếu node bị xóa chính là tail
                if current is self.tail:

                    # Cập nhật tail về node đứng trước nó
                    self.tail = previous

                # Giảm số lượng node trong danh sách
                self.size -= 1

                # Tăng số lượng bài hát đã xóa
                removed_count += 1

                # Chuyển current sang node tiếp theo
                # KHÔNG cập nhật previous vì current vừa bị xóa
                # Node tiếp theo vẫn cần được kiểm tra
                current = next_node

            else:

                # Node hiện tại không cần xóa
                # Giữ current làm node đứng trước node tiếp theo
                previous = current

                # Tiếp tục duyệt
                current = next_node

        # Nếu đã xóa hết tất cả bài hát
        if self.head is None:

            # Danh sách rỗng thì cả head và tail đều phải là None
            self.tail = None

        else:

            # Đảm bảo node cuối không trỏ đến node nào khác
            self.tail.next = None

        # Trả về thông báo tương ứng
        if removed_count == 0:
            return f"Không có bài nào của {artist}."

        return f"Đã bỏ {removed_count} bài của {artist}."

    def to_lines(self):
        """Trả về danh sách bài hát có đánh số thứ tự."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []

        current = self.head

        # Số thứ tự bài hát
        index = 1

        while current is not None:

            # Thêm thông tin bài hát vào danh sách kết quả
            lines.append(f"{index}. {current.value}")

            # Tăng số thứ tự
            index += 1

            # Chuyển sang node tiếp theo
            current = current.next

        return lines


if __name__ == "__main__":

    playlist = ArtistPlaylist()

    # Thêm 6 bài hát
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)
