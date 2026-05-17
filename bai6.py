
n = int(input("Nhập n = "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")

elif n == 0:
    print("Mảng không có phần tử nào")

else:
    arr = []

    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i}: "))
        arr.append(x)

    arr.sort()

    second_max = arr[-2]

    print(second_max)