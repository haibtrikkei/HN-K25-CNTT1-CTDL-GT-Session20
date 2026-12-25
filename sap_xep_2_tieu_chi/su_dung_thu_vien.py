samples = [
    {"id":"p01","name":"Máy tính","price":15000000},
    {"id":"p02","name":"Tủ lạnh","price":7000000},
    {"id":"p03","name":"Máy tính","price":12000000},
    {"id":"p04","name":"Tủ lạnh","price":11000000},
    {"id":"p05","name":"Máy tính","price":18000000},
    {"id":"p06","name":"Máy tính","price":16000000}
]

print("Sử dụng thư viện có sẵn của python: ")
result = sorted(samples, key=lambda p : (p["name"],-p["price"]))

print("Danh sách sắp xếp tăng dần theo tên, nếu tên trùng thì xếp giảm dần theo giá")
for p in result:
    print(p["id"],p["name"],p["price"])