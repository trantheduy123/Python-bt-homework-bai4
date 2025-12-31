'''
Docstring for bai-4-4
Tính thuế thu nhập cá nhân
Yêu cầu: Viết chương trình tính thuế thu nhập cá nhân (thuế/năm)
Thuật giải:
* Nhập:
Tổng thu nhập trong năm
Số người phụ thuộc
Xuất:
Số tiền giảm trừ: Là số tiền không phải đóng thuế
Số tiền chịu thuế (hay Thu nhập tính thuế - TNTT) = Tổng thu nhập - Số tiền giảm trừ
Số tiền thuế phải đóng: Căn cứ theo Số tiền chịu thuế (Thu nhập tính thuế) và tính toán dựa
theo quy tắc:
Bậc thuế
Thu nhập tính thuế
(TNTT) / năm (triệu
đồng)
Thu nhập tính thuế
(TNTT) / tháng (triệu
đông)
Thuế suất
(%)
1 Đến 60 Đến 5 5%
2 Trên 60 đến 120 Trên 5 đến 10 10%
3 Trên 120 đến 216 Trên 10 đến 18 15%
4 Trên 216 đến 384 Trên 18 đến 32 20%
Bài tập Python cơ bản _ Tháng 10/2023 Trang 10
TIT TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN
TH TRUNG TÂM TIN HỌC
5 Trên 384 đến 624 Trên 32 đến 52 25%
6 Trên 624 đến 960 Trên 52 đến 80 30%
7 Trên 960 Trên 80 35%
'''
tong_thu_nhap= int(input('nhap tong thu nhap: '))
so_nguoi = int(input('nhap so nguoi: '))

## tinh so tien giam tru theo nam 
##Giảm trừ bản thân: 11 triệu/tháng = 132 triệu/năm
##Giảm trừ người phụ thuộc: 4.4 triệu/tháng/người = 52.8 triệu/năm/người

def tinh_so_tien_giam_tru(so_nguoi):
    giam_tru_ban_than = 132000000      # 11 triệu/tháng × 12 tháng
    giam_tru_phu_thuoc = so_nguoi * 52800000  # 4.4 triệu/tháng × 12

    tong_giam_tru = giam_tru_ban_than + giam_tru_phu_thuoc

    return tong_giam_tru



def tinh_tien_chiu_thue(tong_thu_nhap, so_nguoi):
    tien_chiu_thue = tong_thu_nhap - tinh_so_tien_giam_tru(so_nguoi)
    return tien_chiu_thue

def tinh_thue_phai_dong(tntt):
    """
    Hàm tính thuế thu nhập cá nhân phải đóng theo năm (lũy tiến từng phần)

    Tham số:
        tntt (float): Thu nhập tính thuế trong năm (đồng)

    Trả về:
        thue (float): Số tiền thuế phải đóng (đồng)
    """
    thue = 0

    if tntt > 960000000:
        thue += (tntt - 960000000) * 0.35
        tntt = 960_000_000

    if tntt > 624000000:
        thue += (tntt - 624_000_000) * 0.30
        tntt = 624_000_000

    if tntt > 384000000:
        thue += (tntt - 384000000) * 0.25
        tntt = 384_000_000

    if tntt > 216000000:
        thue += (tntt - 216000000) * 0.20
        tntt = 216000000

    if tntt > 120000000:
        thue += (tntt - 120000000) * 0.15
        tntt = 120_000_000

    if tntt > 60000000:
        thue += (tntt - 60000000) * 0.10
        tntt = 60000000

    thue += tntt * 0.05

    return thue

giam_tru = tinh_so_tien_giam_tru(so_nguoi)
tntt = tinh_tien_chiu_thue(tong_thu_nhap, so_nguoi)
thue = tinh_thue_phai_dong(tntt)

print(f"So tien giam tru: {giam_tru:,.0f} dong")
print(f"Thu nhap tinh thue (TNTT): {tntt:,.0f} dong")
print(f"Tien thue phai dong: {thue:,.0f} dong")
