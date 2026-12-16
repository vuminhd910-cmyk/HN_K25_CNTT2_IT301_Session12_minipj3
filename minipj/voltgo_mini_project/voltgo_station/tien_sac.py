"""Tính tiền sạc theo bậc."""


def tien_sac(kwh):
    try:
        kwh = float(kwh)
    except (TypeError, ValueError):
        raise ValueError("Số kWh không hợp lệ")
    if kwh < 0:
        raise ValueError("Số kWh không hợp lệ")

    if kwh <= 30:
        return int(kwh * 4000)
    return int(30 * 4000 + (kwh - 30) * 3500)


def dinh_dang_tien(tien):
    tien = int(tien)
    return f"{tien:,}".replace(",", ".") + "đ"
