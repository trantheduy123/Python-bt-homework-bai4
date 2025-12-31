'''
Docstring for bai-4-2

 Yêu cầu: Tính tiền điện dành cho hộ gia đình phải trả khi biết số Kwh tiêu thụ và cách thức tính
theo quy định như sau:
Mức sử dụng trong tháng Giá bán điện
(đông/kWh)
Bậc 1: Cho kWh từ 0 - 50 1.728
Bâc 2: Cho kWh từ 51 - 100 1.786
Bậc 3: Cho kWh từ 101 – 200 2.074
Bậc 4: Cho kWh từ 201 – 300 2.612
Bâc 5: Cho kWh từ 301 – 400 2.919
Bậc 6: Cho kWh từ 401 trở lên 3.015
T
(Nguồn tham khảo: https://www.evn.com.vn/c3/evn-va-khac
'''



def tinh_gia_ban_dien (kwh):
    tien = 0

    if kwh > 400:
        tien += (kwh - 400) * 3015
        kwh = 400

    if kwh > 300:
        tien += (kwh - 300) * 2919
        kwh = 300

    if kwh > 200:
        tien += (kwh - 200) * 2612
        kwh = 200

    if kwh > 100:
        tien += (kwh - 100) * 2074
        kwh = 100

    if kwh > 50:
        tien += (kwh - 50) * 1786
        kwh = 50

    tien += kwh * 1728

    return tien

so_kwh= int(input('nhap so kWh tieu thu: '))
ket_qua = tinh_gia_ban_dien(so_kwh)
print('Tiển điện phải trả',ket_qua, 'dong' )