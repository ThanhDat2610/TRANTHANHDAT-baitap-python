import math

arr = []

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True


while True:
    print("\n================== MENU ===================")
    print("1. Nhập số phần tử cần nhập và giá trị các phần tử")
    print("2. In ra giá trị các phần tử đang quản lý")
    print("3. In ra giá trị các phần tử chẵn và tính tổng")
    print("4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
    print("5. In ra các phần tử là số nguyên tố trong mảng và tính tổng")
    print("6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó")
    print("7. Thêm một phần tử vào vị trí chỉ định")
    print("8. Thoát")
    print("============================================")

    choice = int(input("Lựa chọn của bạn: "))

    if choice == 1:
        n = int(input("Nhập số lượng phần tử: "))

        arr = []

        for i in range(n):
            x = int(input(f"Nhập phần tử thứ {i}: "))
            arr.append(x)

    elif choice == 2:
        if len(arr) == 0:
            print("Mảng rỗng")
        else:
            print("Các phần tử trong mảng:")
            for x in arr:
                print(x, end=" ")
            print()

    elif choice == 3:
        total = 0

        print("Các số chẵn là:")

        for x in arr:
            if x % 2 == 0:
                print(x, end=" ")
                total += x

        print("\nTổng các số chẵn:", total)

    elif choice == 4:
        if len(arr) == 0:
            print("Mảng rỗng")
        else:
            print("Giá trị lớn nhất:", max(arr))
            print("Giá trị nhỏ nhất:", min(arr))

    elif choice == 5:
        total = 0

        print("Các số nguyên tố là:")

        for x in arr:
            if is_prime(x):
                print(x, end=" ")
                total += x

        print("\nTổng số nguyên tố:", total)

    elif choice == 6:
        k = int(input("Nhập số cần tìm: "))

        count = arr.count(k)

        print(f"Số {k} xuất hiện {count} lần trong mảng")

    elif choice == 7:
        x = int(input("Nhập giá trị cần thêm: "))
        pos = int(input("Nhập vị trí cần thêm: "))

        if pos < 0 or pos > len(arr):
            print("Vị trí không hợp lệ")
        else:
            arr.insert(pos, x)
            print("Mảng sau khi thêm:")
            print(arr)


    elif choice == 8:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")