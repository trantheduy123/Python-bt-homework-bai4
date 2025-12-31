'''
Docstring for bai-4-1
Yêu cầu: Viết chương trình tính cước taxi theo biểu phí cơ bản như sau:
Loại xe
Giá mở cửa
(trong phạm vi 500m)
Trong phạm vi
30 km
Từ km thứ 31
trở đi
4 chỗ 11.000 17.600 14.500
7 chỗ 12.000 19.600 17.100
Thời gian chờ: 5 phút đầu miễn phí, từ phút thứ 6 trở đi tính 750₫/ph
500m đầu → tính giá mở cửa

0.5 → 30 km → tính giá/km

Trên 30 km → dùng giá/km thấp hơn

5 phút chờ đầu → miễn phí

Từ phút thứ 6 → 750đ/phút
'''

""" loai_xe=int(input('Nhap loai xe, 4 cho va 7 cho: '))
thoi_gian_cho=int(input('Nhap thoi gian cho (phut): '))
so_km_di=int(input('Nhap so km da di chuyen: '))
if loai_xe !=4 and loai_xe !=7:
    print('Loai xe khong hop le vui long nhap lai') 
else:
    print(f'{loai_xe} cho hop le')
    tien_cho = 0 
    if thoi_gian_cho > 5:
        tien_cho = (thoi_gian_cho - 5) * 750
    if loai_xe == 4:
        if 0 < so_km_di < 0.5:
            tien_di_chuyen=11000
        elif 0.5 < so_km_di < 30:
            tien_di_chuyen= int((11000+(so_km_di-0.5))*17600)
        elif 30 < so_km_di :
            tien_di_chuyen= int(11000+17600*29.5+(so_km_di-30)*14500)
    elif loai_xe == 7:
        if 0 < so_km_di < 0.5:
            tien_di_chuyen=12000
        elif 0.5 < so_km_di < 30:
            tien_di_chuyen= int((12000+(so_km_di-0.5))*19600)
        elif 30 < so_km_di :
            tien_di_chuyen= int(12000+19600*29.5+(so_km_di-30)*17100)

print (f'Tien cho = {tien_cho}')
print (f'Tiển di chuyển = {tien_di_chuyen}')
print (f'Tien cuoc = {tien_cho} + {tien_di_chuyen} = {tien_di_chuyen+tien_cho}')

 """

def nhap_du_lieu():
    loai_xe = int(input("Nhap loai xe (4 cho hoac 7 cho): "))
    thoi_gian_cho = int(input("Nhap thoi gian cho (phut): "))
    so_km_di = float(input("Nhap so km da di chuyen: "))
    return loai_xe, so_km_di, thoi_gian_cho
def tinh_tien_cho(thoi_gian_cho):
    # 5 phút đầu miễn phí
    if thoi_gian_cho <= 5:
        return 0
    else:
        return (thoi_gian_cho - 5) * 750
    
def tinh_tien_di_chuyen(loai_xe, so_km_di):
    # Xác định giá theo loại xe
    if loai_xe == 4:
        gia_mo_cua = 11000
        gia_30km = 17600
        gia_sau_30 = 14500
    elif loai_xe == 7:
        gia_mo_cua = 12000
        gia_30km = 19600
        gia_sau_30 = 17100
    else:
        print("Loai xe khong hop le")
        return 0

    # Tính tiền theo quãng đường
    if so_km_di <= 0.5:
        tien_di_chuyen = gia_mo_cua

    elif so_km_di <= 30:
        tien_di_chuyen = gia_mo_cua + (so_km_di - 0.5) * gia_30km

    else:
        tien_di_chuyen = (
            gia_mo_cua
            + 29.5 * gia_30km
            + (so_km_di - 30) * gia_sau_30
        )

    return int(tien_di_chuyen)

def tinh_tien_di_chuyen(loai_xe, so_km_di):
    # Xác định giá theo loại xe
    if loai_xe == 4:
        gia_mo_cua = 11000
        gia_30km = 17600
        gia_sau_30 = 14500
    elif loai_xe == 7:
        gia_mo_cua = 12000
        gia_30km = 19600
        gia_sau_30 = 17100
    else:
        print("Loai xe khong hop le")
        return 0

    # Tính tiền theo quãng đường
    if so_km_di <= 0.5:
        tien_di_chuyen = gia_mo_cua

    elif so_km_di <= 30:
        tien_di_chuyen = gia_mo_cua + (so_km_di - 0.5) * gia_30km

    else:
        tien_di_chuyen = (
            gia_mo_cua
            + 29.5 * gia_30km
            + (so_km_di - 30) * gia_sau_30
        )

    return int(tien_di_chuyen)
loai_xe, so_km_di, thoi_gian_cho = nhap_du_lieu()

if loai_xe != 4 and loai_xe != 7:
    print("Loai xe khong hop le, vui long nhap lai")
else:
    tien_cho = tinh_tien_cho(thoi_gian_cho)
    tien_di_chuyen = tinh_tien_di_chuyen(loai_xe, so_km_di)
    tong_tien = tien_cho + tien_di_chuyen

    print("Tien cho =", tien_cho)
    print("Tien di chuyen =", tien_di_chuyen)
    print("Tong tien phai tra =", tong_tien)