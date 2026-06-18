# (1) Phân tích lỗi (Code Review) Hãy trả lời các câu hỏi sau:
#
# Giải thích chi tiết tại sao dòng print(f"Chiến binh {w1.name}...") lại văng lỗi AttributeError? Lập trình viên đã thiếu cú pháp gì trong hàm __init__ của lớp Warrior? 
# Lý do gặp lỗi AttributeError là do ở class Warrior đang chưa truyền vào các thuộc tính được kế thừa trong hàm init nên gây ra lỗi AttributeError

# Nếu không dùng super().__init__(...), làm cách nào khác (dù không được khuyến khích) để gọi hàm khởi tạo của Character trực tiếp từ bên trong Warrior?
# Ta có thể dùng cách gọi tên hàm cha Character.__init__(self, name, hp, attack_power)

# Bài toán Toán tử: Giả sử Lỗi 1 đã được sửa. Khi chương trình chạy đến dòng if w1 > w2:, console sẽ in ra lỗi (Exception) tên là gì? Tại sao dấu > lại vô tác dụng với 2 đối tượng tự định nghĩa?
# Tại thiếu hàm __gt__(self, other) vì thế việc so sánh 2 đối tượng trở nên sai và vô tác dụng cũng như sẽ báo lỗi tên TypeError: '>' not supported between instances of 'Warrior' and 'Warrior'

# Để dấu > hoạt động và so sánh 2 chiến binh dựa trên hàm get_total_power(), bạn cần khai báo thêm "Dunder method" (Magic method) nào vào trong lớp Warrior? Hàm này nhận vào mấy tham số?
# Cần khai báo thêm Dunder method __gt__(self, other) trong lớp Warrior hàm này nhận tham số self và other

# (2) Sửa lỗi (Refactoring) Viết lại source code chuẩn chỉnh theo các yêu cầu sau:
# Sử dụng super().__init__(...) trong lớp Warrior để kế thừa chính xác tên, máu và sức mạnh cơ bản.
# Khai báo Dunder method __gt__ (Greater than) để thực hiện kỹ thuật Operator Overloading, cho phép so sánh w1 > w2 dựa trên tổng sức mạnh chiến đấu.
# Kết quả Console kỳ vọng sau khi sửa code:
# Chiến binh Arthur xuất trận!
# Arthur mạnh hơn Lancelot!

# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        # Lỗi 1: Bỏ quên hàm super()
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()

# --- KỊCH BẢN MATCHMAKING LỖI ---
# Tạo 2 đối tượng chiến binh
w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 190

# In thông báo xuất trận
print(f"Chiến binh {w1.name} xuất trận!")

# So sánh sức mạnh bằng toán tử >
if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")
