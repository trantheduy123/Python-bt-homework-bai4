'''
Docstring for bai-4-3
Tính tiền thuê phòng resort
Yêu cầu: Tính tiền thuê phòng của resort theo bảng giá sau:
Mã loại Tên loại phòng Giá 1 đêm Ở từ 2- 3 đêm Ở từ 4 đêm

1 Standard 1,260,000
2 Superior Garden View 1,550,000 Giảm 25% so
3 Superior Ocean View 1,830,000 với giá 1 đêm
Giảm 30% so với
giá 1 đêm
4 Garden View Bungalow 1,830,000
5 Pool View Bungalow 2,120,000
6 Family Room 2,120,000
7 Beach Front Bungalow 2,540,000
8 VIP sea view 4,800,000
'''

print('tiền thuê phòng của resort theo giá 1 dem')
print('1. Standard 1,260,000')
print('2. Superior Garden View 1,550,000')
print('3. Superior Ocean View 1,830,000')
print('4. Garden View Bungalow 1,830,000')
print('5. Pool View Bungalow 2,120,000')
print('6. Family Room 2,120,000')
print('7. Beach Front Bungalow 2,540,000')
print('8. VIP sea view 4,800,000')


def tinh_gia_phong (loai_phong,so_dem):
    if loai_phong == '1':
        gia = 1260000
    elif loai_phong == '2':
        gia = 1550000
    elif loai_phong == '3':
        gia = 1830000  
    elif loai_phong == '4':
        gia = 1830000  
    elif loai_phong == '5':
        gia = 2120000     
    elif loai_phong == '6':
        gia = 2120000
    elif loai_phong == '7':
        gia = 2540000
    elif loai_phong == '8':
        gia = 2540000
    else:
        print('ma phong khong hop le')
    
    if so_dem >= 4:
        giam_gia = 0.30
    elif so_dem >= 2:
        giam_gia = 0.25
    else:
        giam_gia = 0
    
    tien = gia * so_dem * (1 - giam_gia)
    return tien
    
loai_phong=input('chon 1 loai phong tuong ung: ')
so_dem=int(input('chon so dem luu tru: '))

ket_qua = tinh_gia_phong(loai_phong,so_dem)
print(f"Tiền thuê phòng phải trả: {ket_qua:,.0f} đồng")




