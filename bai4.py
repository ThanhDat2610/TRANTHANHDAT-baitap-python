
n = int(input("Nhập n = "))


if n == 0:
    print("Không có ký tự số")

else:
    arr = []

  
    for i in range(n):
        char = input(f"Nhập ký tự thứ {i}: ")
        arr.append(char)

    result = []

    for char in arr:
        if char.isdigit():
            result.append(char)

   
    if len(result) > 0:
        for x in result:
            print(x, end=" ")
    else:
        print("Không có ký tự số")