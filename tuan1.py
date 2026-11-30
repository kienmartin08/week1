#c1
#n = int(input())
#print(n*2)



#c2
#a,b = map(float,input().split())
#dt_trongcay = a*b - 3.14*(b/2)**2
#print(f"{dt_trongcay:.2f}")



#c3
#c = input()
#if 'A' <= c <= 'Z':
#    print(chr(ord(c)+32))
#elif 'a' <= c <= 'z':
#    print(chr(ord(c)-32))
#else:
#    print("Vui lòng nhập lại")



#c4
#c = input()
#if 'a' <= c <= 'z' or 'A' <= c <= 'Z':
#    print(c,"là kí tự alphabet")
#else:
#    print(c,"không phải là kí tự alphabet")



#c5
#c = input()
#if c == 'A':
#    print(chr(ord(c)+32))
#else:
#    print(chr(ord(c)+31))



#c6
#a,b,c = map(float,input().split())
#if a+b>c and b+c>a and a+c>b:
#    p = (a+b+c)/2
#    dt=(p*(p-a)*(p-b)*(p-c))**(1/2)
#    print(f"{dt:.1f}")
#else:
#    print("Không phải 3 cạnh của tam giác")



#c7
#a = input()
#if len(a)>=20:
#    print(a[4],a[8])
#else:
#    print("Chưa đủ độ dài")



#c8
#a = input("Tên chủ hộ: ")
#b = int(input("Chỉ số tháng trước:"))
#c = int(input("Chỉ số tháng này:"))
#so_dien = c - b
#tien_dien = 0
#if so_dien <= 50:
#    tien_dien = so_dien * 1984
#elif so_dien <= 100:
#    tien_dien = 50 * 1984 + (so_dien - 50) * 2050
#elif so_dien <= 200:
#    tien_dien = 50 * 1984 + 50 * 2050 + (so_dien - 100) * 2380
#elif so_dien <= 300:
#    tien_dien = 50 * 1984 + 50 * 2050 + 100 * 2380 + (so_dien - 200) * 2998
#elif so_dien <= 400:
#    tien_dien = 50 * 1984 + 50 * 2050 + 100 * 2380 + 100 * 2998 + (so_dien - 300) * 3350
#else:
#    tien_dien = (50 * 1984 + 50 * 2050 + 100 * 2380 + 
#                 100 * 2998 + 100 * 3350 + (so_dien - 400) * 3460)
#tong_tien = int(tien_dien * 1.08)
#print("Ho va ten:", a)
#print("Tien phai tra la:", tong_tien)



#1 số bài tập khác
#c1
#a = int(input())
#if a % 2 == 0:
#    print(a,"là số chẵn")
#else:
#    print(a,"là số lẻ")



#c2
#a = int(input())
#if a % 5 == 0:
#    if a % 10 == 0:
#        print("False")
#    else:
#        print("True")
#else:
#    print("False")



#c3
#a = int(input())
#print(a%15==0)



#c4
#a = int(input())
#b = 2026 - a
#if b > 17:
#    print("Đủ tuổi đi bầu cử")
#else:
#   print("Không đủ tuổi đi bầu cử")



#c5
#,b = map(float,input().split())
#if a == b:
 #   print("2 số bằng nhau")
#else:
#    print(max(a,b))



#c6
#c = input()
#if 'a' <= c <= 'z' or 'A' <= c <= 'Z':
#    print(c,"là chữ cái")
#else:
#    print(c,"là số")



#c7
#diem = float(input())
#if diem < 0 or diem > 10:
#    print("Điểm không hợp lệ! Vui lòng nhập trong khoảng từ 0 đến 10.")
#elif diem >= 8:
 #   print("Học lực: Giỏi")
#elif diem >= 6.5:
#    print("Học lực: Khá")
#elif diem >= 5:
#    print("Học lực: Trung bình")
#else:
#    print("Học lực: Yếu")



#c8
#a = int(input())
#if (a%4==0 and a%100!=0) or (a%400==0):
#    print(a,"là năm nhuận")
#else:
#    print(a,"không là năm nhuận")



#c9
#n = int(input("Nhập một số nguyên từ 0 đến 9: "))
#match n:
#    case 0:
#        print("Không")
#    case 1:
#        print("Một")
#    case 2:
#        print("Hai")
#    case 3:
#        print("Ba")
#    case 4:
#        print("Bốn")
#    case 5:
#        print("Năm")
#    case 6:
#        print("Sáu")
#    case 7:
#        print("Bảy")
#    case 8:
#        print("Tám")
#    case 9:
#        print("Chín")
#    case _:
#        print("Số không hợp lệ! Vui lòng nhập số từ 0 đến 9.")



#c10
#a = float(input("Nhập điểm: "))
#if a>=4:
 #   print("Qua môn")
#else:
#    print("Học lại")



#c11
#a = int(input("Nhập năm sinh: "))
#b = 2025 - a
#if b > 17:
#    print("Đủ 18 tuổi")
#else:
#   print("Không đủ 18 tuổi")
