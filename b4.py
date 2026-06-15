import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s'
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def display_roster(roster_list):
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return

    for p in roster_list:
        try:
            name = p["name"]

            if p.get("status") == "Benched":
                name = name + " [DỰ BỊ]"

            print(p["player_id"], "|", name, "|", p.get("role"), "|", p.get("salary"), "|", p.get("status"))

        except KeyError:
            print("Lỗi dữ liệu tuyển thủ")

    logging.info("Coach viewed the team roster")

def sign_player(roster_list):
    print("\n--- CHIÊU MỘ ---")

    player_id = input("Nhập mã: ").strip().upper()

    for p in roster_list:
        if p["player_id"] == player_id:
            print("Mã đã tồn tại")
            logging.warning("Failed to sign player - Duplicate player ID " + player_id)
            return

    name = input("Tên: ")
    role = input("Vị trí: ")

    while True:
        try:
            salary = float(input("Lương: "))
            if salary <= 0:
                print("Lương phải > 0")
                continue
            break
        except:
            print("Lương phải là số")
            logging.warning("Invalid salary input")
    
    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }

    roster_list.append(new_player)
    print("Đã thêm:", name)

    logging.info("Signed new player " + name + " with salary " + str(salary))


def update_player_status(roster_list):
    print("\n--- UPDATE ---")

    player_id = input("Nhập ID: ").strip().upper()

    player = None
    for p in roster_list:
        if p["player_id"] == player_id:
            player = p
            break

    if player is None:
        print("Không tìm thấy")
        logging.warning("Failed update - Player ID not found " + player_id)
        return

    print("Tên:", player["name"])
    print("Lương:", player.get("salary"))
    print("Trạng thái:", player.get("status"))

    print("\n1. Đổi lương")
    print("2. Đổi trạng thái")

    choice = input("Chọn: ")

    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập lương mới: "))
                if new_salary <= 0:
                    print("Lương phải > 0")
                    continue

                old_salary = player["salary"]
                player["salary"] = new_salary

                logging.info("Updated player " + player_id + " salary from " + str(old_salary) + " to " + str(new_salary))
                break

            except:
                print("Sai định dạng")

    elif choice == "2":
        print("1. Active")
        print("2. Benched")

        st = input("Chọn: ")

        old_status = player["status"]

        if st == "1":
            player["status"] = "Active"
        else:
            player["status"] = "Benched"

        logging.info("Updated player " + player_id + " status from " + old_status + " to " + player["status"])


def calculate_actual_pay(player):
    if player.get("status") == "Benched":
        return player.get("salary", 0) * 0.5
    return player.get("salary", 0)


def generate_payroll_report(roster_list):
    print("\n--- PAYROLL ---")

    if len(roster_list) == 0:
        print("Đội hình trống")
        return

    total = 0

    for p in roster_list:
        try:
            total += calculate_actual_pay(p)
        except:
            print("Lỗi dữ liệu")
            logging.error("Missing key salary")
            return

    print("Tổng lương:", total)
    logging.info("Generated monthly payroll report. Total: " + str(total))


while True:
    print("\n===== MENU =====")
    print("1. Xem đội hình")
    print("2. Chiêu mộ")
    print("3. Cập nhật")
    print("4. Báo cáo lương")
    print("5. Thoát")

    choice = input("Chọn: ")

    if choice == "1":
        display_roster(roster)
    elif choice == "2":
        sign_player(roster)
    elif choice == "3":
        update_player_status(roster)
    elif choice == "4":
        generate_payroll_report(roster)
    elif choice == "5":
        print("Thoát")
        logging.info("System shutdown")
        break
    else:
        print("Sai lựa chọn")