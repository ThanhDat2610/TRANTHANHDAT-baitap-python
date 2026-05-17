
arr = list(map(int, input("Nhập các số nguyên cách nhau bởi dấu cách: ").split()))


result = []

for num in arr:
    if num >= 10:
        result.append(num)

if len(result) > 0:
    for num in result:
        print(num, end=" ")
else:
    print("Không có số nào lớn hơn 10")