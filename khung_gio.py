"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23), hoặc None nếu chuỗi không hợp lệ."""
    text = text.strip()

    # Kiểm tra cấu trúc trước khi chuyển sang số để tránh ValueError.
    if len(text) != 5 or text[2] != ":":
        return None

    if not (text[0].isdigit() and text[1].isdigit()
            and text[3].isdigit() and text[4].isdigit()):
        return None

    hour = int(text[0:2])
    minute = int(text[3:5])

    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        return None

    return hour


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ)."""
    counts = [0] * 24
    invalid = 0

    # Chỉ duyệt times một lần; không lưu lại từng thời điểm.
    for time_text in times:
        hour = parse_hour(time_text)

        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1

    return counts, invalid


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm."""
    counts, invalid = count_by_hour(times)

    peak_hour = -1
    peak_count = 0

    # Duyệt từ giờ 0 đến 23 và chỉ cập nhật khi lớn hơn.
    # Vì vậy nếu bằng nhau, giờ xuất hiện trước (sớm hơn) được giữ lại.
    for hour in range(24):
        if counts[hour] > peak_count:
            peak_count = counts[hour]
            peak_hour = hour

    if peak_hour == -1:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."

    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - "
        f"{peak_hour:02d}:59 ({peak_count} đơn). "
        f"Bỏ qua {invalid} dòng lỗi."
    )


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
