"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    
        self.tail = None    
        self.size = 0       

    def _normalize_artist(self, artist):
        """Chuẩn hóa tên ca sĩ: xóa khoảng trắng hai đầu và viết hoa chữ cái đầu mỗi từ."""
        return artist.strip().title()

    def _get_artist(self, node):
        """Lấy tên ca sĩ từ chuỗi giá trị của node."""
        return node.value.split(" - ")[2]

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        clean_code = code.strip().upper()
        clean_title = title.strip()
        clean_artist = self._normalize_artist(artist)
        song_text = f"{clean_code} - {clean_title} - {clean_artist}"

        new_node = Node(song_text)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node   
            self.tail = new_node        

        self.size += 1
        return f"Đã thêm: {song_text}"

    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        target_artist = self._normalize_artist(artist)
        count = 0
        current = self.head
        while current is not None:
            if self._get_artist(current) == target_artist:
                count += 1
            current = current.next
        return count

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        target_artist = self._normalize_artist(artist)
        removed = 0
        while self.head is not None and self._get_artist(self.head) == target_artist:
            self.head = self.head.next
            self.size -= 1
            removed += 1
        if self.head is None:
            self.tail = None
        else:
            prev = self.head
            current = self.head.next
            while current is not None:
                if self._get_artist(current) == target_artist:
                    prev.next = current.next        
                    current = current.next          
                    self.size -= 1
                    removed += 1
                else:
                    prev = current
                    current = current.next
            self.tail = prev                

        if removed == 0:
            return f"Không có bài nào của {target_artist}."
        return f"Đã bỏ {removed} bài của {target_artist}."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        current = self.head
        index = 1
        while current is not None:
            lines.append(f"{index}. {current.value}")
            current = current.next
            index += 1
        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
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
