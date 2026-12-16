"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        lua_chon = input("Chọn chức năng (0-10): ").strip()
        print()

        try:
            if lua_chon == "0":
                print("Tạm biệt!")
                return
            elif lua_chon == "1":
                bien_so = chuan_hoa_bien_so(input("Biển số: ").strip())
                muc_pin = input("Mức pin (%): ").strip()
                loai, bien_so = tram.xe_den(bien_so, muc_pin)
                if loai == "uu_tien":
                    print(f"Đã xếp {bien_so} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bien_so} vào hàng thường.")
            elif lua_chon == "2":
                bien_so = tram.goi_xe()
                if bien_so is None:
                    print("Hàng chờ trống.")
                else:
                    print(f"Mời xe {bien_so} vào trụ sạc.")
            elif lua_chon == "3":
                bien_so = chuan_hoa_bien_so(input("Biển số rời hàng: ").strip())
                if tram.roi_hang(bien_so):
                    print(f"Đã bỏ {bien_so} khỏi hàng chờ.")
                else:
                    print("Không tìm thấy xe trong hàng chờ.")
            elif lua_chon == "4":
                uu_tien = tram.xem_hang_uu_tien()
                thuong = tram.xem_hang_thuong()
                print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                print(f"Thường ({len(thuong)}): {noi(thuong)}")
            elif lua_chon == "5":
                bien_so = chuan_hoa_bien_so(input("Biển số đặt lịch: ").strip())
                lich.dat_lich(bien_so)
                print(f"Đã đặt lịch cho {bien_so}.")
            elif lua_chon == "6":
                bien_so = chuan_hoa_bien_so(input("Biển số huỷ lịch: ").strip())
                if lich.huy_lich(bien_so):
                    print(f"Đã huỷ lịch của {bien_so}.")
                else:
                    print("Không tìm thấy xe trong lịch sạc.")
            elif lua_chon == "7":
                bien_so = lich.hoan_tac()
                if bien_so is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bien_so}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif lua_chon == "8":
                bien_so = lich.lam_lai()
                if bien_so is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bien_so}.")
            elif lua_chon == "9":
                kwh = input("Số kWh: ").strip()
                tien = tien_sac(kwh)
                print(f"Tiền sạc {dinh_dang_kwh(kwh)} kWh: {dinh_dang_tien(tien)}")
            elif lua_chon == "10":
                cac_n = [100, 200, 400, 800, 1600]
                print("n\tms_list\tms_linked\tms_deque")
                for n, ms_list, ms_linked, ms_deque in do_goi_het(cac_n):
                    print(f"{n}\t{ms_list:.1f}\t{ms_linked:.1f}\t{ms_deque:.1f}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except (ValueError, IndexError) as loi:
            print(str(loi))
        except EOFError:
            print("Tạm biệt!")
            return

        print()


def dinh_dang_kwh(kwh):
    gia_tri = float(kwh)
    return str(int(gia_tri)) if gia_tri.is_integer() else str(gia_tri).replace(".", ",")


if __name__ == "__main__":
    main()
