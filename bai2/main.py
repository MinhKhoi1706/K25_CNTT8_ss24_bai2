# 1) Nếu 'points' là public: dữ liệu có thể bị gán sai (âm, chuỗi), gây hỏng logic, báo cáo sai, lỗi DB.
# 2) Để kiểm duyệt khi gán giá trị dùng decorator: @points.setter (kết hợp @property).
# 3) is_eligible_for_voucher không dùng dữ liệu instance => self là thừa; bắt buộc tạo object mới để gọi là thiết kế kém.
# 4) Dùng @staticmethod để gọi trực tiếp MemberCard.is_eligible_for_voucher(...). Khác @classmethod: staticmethod không nhận cls; classmethod nhận cls và có thể truy cập/ thay đổi thuộc tính lớp.


class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        try:
            if not isinstance(value, int) or value < 0:
                raise ValueError
        except Exception:
            print("Dữ liệu điểm không hợp lệ!")
            return
        self.__points = value

    def add_points(self, amount):
        try:
            if not isinstance(amount, int) or amount <= 0:
                print("Số điểm thêm không hợp lệ!")
                return
        except Exception:
            print("Số điểm thêm không hợp lệ!")
            return
        self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200_000


def demo():
    try:
        import sys
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except Exception:
            pass
    except Exception:
        pass

    print("PHẦN 2: KIỂM CHỨNG (Refactoring)")
    card1 = MemberCard('Nguyen Van A', 150)
    print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")

    print('\nThử gán điểm âm: card1.points = -50')
    card1.points = -50
    print(f"Sau gán, Điểm: {card1.points}")

    print('\nThử gán chuỗi: card1.points = "năm mươi"')
    card1.points = "năm mươi"
    print(f"Sau gán, Điểm: {card1.points}")

    print('\nThêm điểm hợp lệ: card1.add_points(50)')
    card1.add_points(50)
    print(f"Sau add, Điểm: {card1.points}")

    print('\nKiểm tra voucher gọi trực tiếp từ Class: MemberCard.is_eligible_for_voucher(250000)')
    print('Kết quả:', MemberCard.is_eligible_for_voucher(250000))


if __name__ == '__main__':
    demo()
