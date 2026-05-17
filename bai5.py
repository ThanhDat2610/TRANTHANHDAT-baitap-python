
n = int(input("Nhập n = "))


if n < 0:
    print("Số lượng phần tử không được âm")

elif n == 0:
    print("Mảng không có phần tử")

else:
    arr = []

  
    for i in range(n):
        x = input(f"Nhập phần tử thứ {i}: ")
        arr.append(x)

    total = 0
    found = False

    
    for x in arr:
        
        if x.startswith('-'):
            temp = x[1:]
        else:
            temp = x


        if temp.isdigit():
            total += int(x)
            found = True

    if found:
        print(total)
    else:
        print("Không có phần tử nào là số")