import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"  
)

ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]

def calculate_total_revenue(ticket_list) -> float:
    """Tính tổng doanh thu từ các vé có trạng thái 'Booked'."""
    total = 0.0
    for ticket in ticket_list:
        if "price" not in ticket:
            raise KeyError("price")
        if ticket.get("status") == "Booked":
            total += ticket["price"]
    return total

def display_tickets(tickets):
    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<6} | {'Tên Khách Hàng':<15} | {'Giá Vé':<7} | {'Chỗ Ngồi':<8} | {'Trạng Thái'}")
    print("-" * 65)
    
    try:
        if not tickets:
            print("Hiện chưa có vé nào trong hệ thống.")
            logging.info("User viewed ticket list.")
            return

        for ticket in tickets:
            if not all(k in ticket for k in ["ticket_id", "buyer_name", "price", "status", "seat"]):
                missing_key = [k for k in ["ticket_id", "buyer_name", "price", "status", "seat"] if k not in ticket][0]
                raise KeyError(missing_key)
                
            t_id = ticket["ticket_id"]
            name = ticket["buyer_name"]
            price = ticket["price"]
            status = ticket["status"]
            seat = f"{ticket['seat'][0]}-{ticket['seat'][1]}"
            
            status_str = "Cancelled [ĐÃ HỦY]" if status == "Cancelled" else "Booked"
            print(f"{t_id:<6} | {name:<15} | {price:<7} | {seat:<8} | {status_str}")
            
        logging.info("User viewed ticket list.")
    except KeyError as e:
        print(f"Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
        logging.error(f"Missing key while displaying ticket: {e}")
    print("-" * 65)

def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")
    
    while True:
        ticket_id = input("Nhập mã vé: ").strip()
        if not ticket_id:
            print("Mã vé không được để trống. Vui lòng nhập lại.")
            continue
        
        duplicate = any(t["ticket_id"] == ticket_id for t in tickets)
        if duplicate:
            print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            return
        break

    buyer_name = input("Nhập tên khách hàng: ").strip()

    while True:
        try:
            price_input = input("Nhập giá vé: ").strip()
            price = float(price_input)
            if price <= 0:
                print("\nGiá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nGiá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    seat_zone = input("Nhập khu vực ghế: ").strip().upper()
    
    while True:
        try:
            seat_num = int(input("Nhập số ghế: ").strip())
            if seat_num <= 0:
                print("Số ghế phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nSố ghế phải là số nguyên. Vui lòng nhập lại.")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_zone, seat_num)
    }
    tickets.append(new_ticket)
    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")

def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip()
    
    found_ticket = None
    for t in tickets:
        if t["ticket_id"] == ticket_id:
            found_ticket = t
            break
            
    if not found_ticket:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return

    new_zone = input("Nhập khu vực ghế mới: ").strip().upper()
    
    while True:
        try:
            new_num = int(input("Nhập số ghế mới: ").strip())
            if new_num <= 0:
                print("Số ghế phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nSố ghế phải là số nguyên. Vui lòng nhập lại.")
            
    found_ticket["seat"] = (new_zone, new_num)
    print(f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_zone}-{new_num}.")
    logging.info(f"Seat changed for ticket {ticket_id} to {new_zone}-{new_num}")

def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip()
    
    for t in tickets:
        if t["ticket_id"] == ticket_id:
            if t["status"] == "Cancelled":
                print(f"\nVé {ticket_id} đã ở trạng thái Cancelled trước đó.")
                return
            t["status"] = "Cancelled"
            print(f"\nThành công: Vé {ticket_id} đã được hủy.")
            logging.warning(f"Ticket {ticket_id} has been cancelled.")
            return
            
    print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
    logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")

def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")
    booked_count = sum(1 for t in tickets if t.get("status") == "Booked")
    cancelled_count = sum(1 for t in tickets if t.get("status") == "Cancelled")
    
    try:
        total_revenue = calculate_total_revenue(tickets)
        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {total_revenue:,.1f}")
        logging.info(f"Revenue report generated. Total: {total_revenue}")
    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")
        logging.error(f"Missing key while calculating revenue: {e}")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        match choice:
            case "1":
                display_tickets(ticket_db)
            case "2":
                book_ticket(ticket_db)
            case "3":
                change_seat(ticket_db)
            case "4":
                cancel_ticket(ticket_db)
            case "5":
                calculate_revenue(ticket_db)
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
                logging.info("Ticket management system closed.")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()