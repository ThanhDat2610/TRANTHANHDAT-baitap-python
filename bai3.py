
n = int(input("Nhập số lượng phần tử n = "))


if n < 0:
    print("Số lượng phần tử không hợp lệ")

elif n == 0:
    print("Mảng không có phần tử")

else:
    arr = []

    for i in range(n):
        x = float(input(f"Nhập phần tử thứ {i}: "))
        arr.append(x)

    
    count = 0

    for num in arr:

        if num < 0 and num == int(num):
            count += 1


    print(count)