
arr = list(map(int, input("Nhập các số nguyên cách nhau bởi dấu cách: ").split()))


if len(arr) == 0:
    print("Không có số lớn nhất")
else:

    max_num = max(arr)

    position = arr.index(max_num)


    print("Số lớn nhất:", max_num)
    print("Vị trí:", position)