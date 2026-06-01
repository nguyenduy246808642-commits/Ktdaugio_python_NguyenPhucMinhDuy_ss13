car = [
         {
         	"id": 1, 
         	"type": "Xe máy",
         	"owner": "Nguyễn Văn A"
         },
         {
         	"id": 2, 
         	"type": "Ô tô",
         	"owner": "Nguyễn Văn B"
         }
]

while True:
    print("==================================")
    print("QUẢN LÝ BÃI XE - SMART PARKING")
    print("==================================")

    print("1. Thêm xe mới ")
    print("2. Hiển thị danh sách xe")
    print("3. Tìm kiếm theo mã ID")
    print("4. Xóa xẽ khỏi bãi")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn:")
    match choice:
        case '1':
            while True:
                add_type = input("Loại xe thêm mới là: ").upper().strip()
                add_owner = input("Tên chủ xe: ").upper().strip()
                if add_type == "" or add_owner == "":
                    print("Loại xe và chủ xe không được để trống")
                else:
                    car.append({
                        "id" : car['id'] + 1,
                        "type" : add_type,
                        "owner": add_owner
                    })
                    print("Đã thêm thành công")
                    break
        case '2':
            if car == []:
                print("Bãi xe hiện đđang trống")
            else:
                print(f"{'ID':<5} | {'LOẠI XE':<10} | {'CHỦ XE':<20}")
                for i in car:
                    print(f"{i['id']:<5} | {i['type']:<5} | {i['owner']:<20}")
                    break
        case '3':
            search = int(input("Nhập ID xe muốn tìm kiếm: "))
            done = False
            for i in car:
                if search == i['id']:
                    done = True
                    print(car[0])
            if done == False:
                print("Không tìm thấy xe có ID trên")
        case '4':
            search_id = int(input("Nhập mã id muốn tìm kiếm: "))
