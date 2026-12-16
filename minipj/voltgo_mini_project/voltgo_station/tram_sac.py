"""Quản lý hàng xe chờ và danh sách 5 xe vừa gọi."""
from ctdl import LinkedQueue


def chuan_hoa_bien_so(bien_so):
    if not isinstance(bien_so, str):
        raise ValueError("Biển số không hợp lệ")
    bien_so = bien_so.strip().upper()
    bien_so = " ".join(bien_so.split())
    if not bien_so:
        raise ValueError("Biển số không hợp lệ")
    return bien_so


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.vua_goi = []
        self._lan_goi = "uu_tien"

    def xe_den(self, bien_so, muc_pin):
        bien_so = chuan_hoa_bien_so(bien_so)
        try:
            pin = float(muc_pin)
        except (TypeError, ValueError):
            raise ValueError("Mức pin không hợp lệ")
        if pin < 0 or pin > 100:
            raise ValueError("Mức pin không hợp lệ")

        if pin < 20:
            self.hang_uu_tien.enqueue(bien_so)
            return "uu_tien", bien_so
        self.hang_thuong.enqueue(bien_so)
        return "thuong", bien_so

    def goi_xe(self):
        if self._lan_goi == "uu_tien" and not self.hang_uu_tien.is_empty():
            bien_so = self.hang_uu_tien.dequeue()
            self._lan_goi = "thuong"
        elif not self.hang_thuong.is_empty():
            bien_so = self.hang_thuong.dequeue()
            self._lan_goi = "uu_tien"
        elif not self.hang_uu_tien.is_empty():
            bien_so = self.hang_uu_tien.dequeue()
            self._lan_goi = "thuong"
        else:
            return None

        self.vua_goi.insert(0, bien_so)
        if len(self.vua_goi) > 5:
            self.vua_goi.pop()
        return bien_so

    def roi_hang(self, bien_so):
        bien_so = chuan_hoa_bien_so(bien_so)
        return self.hang_uu_tien.roi_hang(bien_so) or self.hang_thuong.roi_hang(bien_so)

    def xem_hang_uu_tien(self):
        return self.hang_uu_tien.to_list()

    def xem_hang_thuong(self):
        return self.hang_thuong.to_list()

    def danh_sach_vua_goi(self):
        return list(self.vua_goi)
