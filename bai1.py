

# for i in range(1,21):
#     if i % 3 ==0 and i % 5 == 0 :
#         print(f'số này {i} đều chia hết cho cả 3 và 5 ')
#     elif i % 3 == 0:
#         print(f'số này {i} chia hết cho 3')
#     elif i % 5 ==0:
#         print(f'số này {i} chia hết cho 5')
  
# nếu số nhập vào là 1 thì in xin chào , số nhập vào là 0 thì in tạm bt , đến khi nào nhập 0 thì dừng

# number = 1 
# while number != 0:
#     number = int(input('nhập số: '))
#     if number == 1: 
#         print('xin chào ')
#     elif number == 0: 
#      print('tạm biệt ')
#     else :
#         print('không có ')


# menu = 1 
# while menu != 3:
#     print('====MeNu===')
#     print('1.nhập tên')
#     print('2.xóa')
#     print('3.thoat')


#     menu = int(input('nhập số'))
#     if menu == 1:
#        name = (input('nhập tên '))
#        print(f'xin chào {name}')
#     elif menu == 2:
#        name == ""
#        print(f'tạm biệt {name}')
#     elif menu == 3 :
#        print('thoat')


print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")
total_budget = 0
# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    # Khởi tạo chiếc hộp đựng tổng tiền

    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input(" Nhập mức lương (VND): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")
    
#  total_budget = 0 đang được gán bên trong vòng lặp for.
# Mỗi khi vòng lặp chạy lại một lần, chương trình lại khởi tạo lại total_budget về 0.
