"""Phát hiện lượt bấm "Đặt phòng" bị lặp trong k bản ghi gần nhất trên iVIVU: bảng băm nhớ vị trí gần nhất."""


def key_of(record):
    """Có sẵn. Khóa so sánh của một bản ghi (mã khách, mã phòng, ngày): bỏ khoảng trắng, đổi chữ hoa."""
    return tuple(part.strip().upper() for part in record)


def first_repeat_brute(records, k):
    """Vét cạn để đối chiếu: trả (i, j) với j nhỏ nhất sao cho có i < j, j - i <= k, cùng khóa (i lớn nhất có thể); không có thì None."""
    if k < 0:
        raise ValueError("k không được âm")
    if k == 0 or not records:
        return None
    keys = [key_of(record) for record in records]
    for j in range(len(records)):
        start = max(0, j - k)
        for i in range(j - 1, start - 1, -1):
            if keys[i] == keys[j]:
                return (i, j)
    return None


def repeats_within(records, k):
    """Duyệt một lượt: list vị trí j (tăng dần) mà bản ghi cùng khóa gần nhất đứng trước nó cách không quá k vị trí."""
    if k < 0:
        raise ValueError("k không được âm")
    if k == 0 or not records:
        return []
    last_seen = {}
    repeated_indices = []
    for j, record in enumerate(records):
        key = key_of(record)
        prev_index = last_seen.get(key)
        if prev_index is not None and j - prev_index <= k:
            repeated_indices.append(j)
        # Luôn cập nhật vị trí gần nhất kể cả khi bản ghi hiện tại bị coi là bấm lặp
        last_seen[key] = j
    return repeated_indices


def first_repeat(records, k):
    """Như first_repeat_brute nhưng chỉ duyệt một lượt với từ điển: trả (vị trí gần nhất cùng khóa, j) của lượt lặp đầu tiên, hoặc None."""
    if k < 0:
        raise ValueError("k không được âm")
    if k == 0 or not records:
        return None
    last_seen = {}
    for j, record in enumerate(records):
        key = key_of(record)
        prev_index = last_seen.get(key)
        if prev_index is not None and j - prev_index <= k:
            return (prev_index, j)
        # Luôn cập nhật vị trí gần nhất để các lần bấm sau đối chiếu đúng khoảng cách
        last_seen[key] = j
    return None


def clean(records, k):
    """List mới gồm các bản ghi không bị coi là bấm lặp, giữ nguyên thứ tự; không đổi list records."""
    repeated_set = set(repeats_within(records, k))
    return [record for index, record in enumerate(records) if index not in repeated_set]


def repeat_line(records, k):
    """Dòng tổng kết: "k = 2: 2 lượt bấm lặp ở dòng 3, 9; giữ 7/9 bản ghi" hoặc "k = 0: không có lượt bấm lặp; giữ 9/9 bản ghi"."""
    repeated_indices = repeats_within(records, k)
    total = len(records)
    kept = total - len(repeated_indices)
    if not repeated_indices:
        return f"k = {k}: không có lượt bấm lặp; giữ {kept}/{total} bản ghi"
    lines = ", ".join(str(index + 1) for index in repeated_indices)
    return f"k = {k}: {len(repeated_indices)} lượt bấm lặp ở dòng {lines}; giữ {kept}/{total} bản ghi"


if __name__ == "__main__":
    records = [("KH07", "P204", "12/03"), ("KH11", "P101", "12/03"), ("KH07", "P204", "12/03"), ("KH20", "P305", "13/03"),
               (" kh11", "p101 ", "12/03"), ("KH07", "P204", "14/03"), ("KH20", "P305", "13/03"), ("KH07", "P204", "12/03"),
               ("KH07", "P204", "12/03")]
    for k in [2, 3, 5, 1, 0]:
        print(repeat_line(records, k))
    print(first_repeat(records, 2), first_repeat(records, 1), first_repeat(records, 0))
    print(len(clean(records, 3)), clean(records, 3)[-1])
