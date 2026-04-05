# Lab 4: Vòng lặp và Xử lý dữ liệu
def bai_1():
    print("--- Bài 1: Tính tổng các số từ 1 đến n ---")
    n = int(input("Nhập n: "))
    tong = 0
    for i in range(1, n + 1):
        tong += i
    print(f"Tổng từ 1 đến {n} là: {tong}")

def bai_2():
    print("\n--- Bài 2: Bảng cửu chương ---")
    num = int(input("Bạn muốn xem bảng cửu chương mấy? "))
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

def main():
    while True:
        print("\n===== MENU LAB 4 =====")
        print("1. Chạy Bài 1")
        print("2. Chạy Bài 2")
        print("0. Thoát")
        chon = input("Chọn bài muốn chạy: ")
        
        if chon == '1':
            bai_1()
        elif chon == '2':
            bai_2()
        elif chon == '0':
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()