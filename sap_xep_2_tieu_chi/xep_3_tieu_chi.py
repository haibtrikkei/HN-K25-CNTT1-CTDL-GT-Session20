"""
Sắp xếp danh sách sản phẩm tăng dần theo tên sản phẩm
Nếu tên trùng nhau thì sắp xếp giảm dần theo giá
Nếu giá trùng nhau thì tăng dần theo năm sản xuất
Sắp xếp theo thuật toán merge sort
"""

samples = [
    {"id":"p01","name":"Máy tính","price":15000000,"year":2024},
    {"id":"p02","name":"Tủ lạnh","price":7000000,"year":2026},
    {"id":"p03","name":"Máy tính","price":12000000,"year":2025},
    {"id":"p04","name":"Tủ lạnh","price":11000000,"year":2021},
    {"id":"p05","name":"Máy tính","price":18000000,"year":2023},
    {"id":"p06","name":"Máy tính","price":12000000,"year":2022}
]

def compare_product(p1, p2):
    if p1["name"] != p2["name"]:
        return p1["name"] < p2["name"]
    elif p1["price"] != p2["price"]:
        return p1["price"] > p2["price"]
    else:
        return p1["price"] < p2["price"]

def merge(left, right):
    result = []
    i = j = 0
    while i<len(left) and j<len(right):
        if compare_product(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return merge(left, right)

result = merge_sort(samples)
print("Danh sách sắp xếp tăng dần theo tên, nếu tên trùng thì xếp giảm dần theo giá, nếu giá trùng thì sắp xếp tăng dần theo năm")
for p in result:
    print(p["id"],p["name"],p["price"],p["year"])