ho_ten = input("Nhap ho va ten benh nhan: ").strip()
tuoi_input = input("Nhap tuoi benh nhan: ").strip()

if not ho_ten or not tuoi_input.isdigit():
    print("Loi: Ten khong duoc bo trong hoac Tuoi nam ngoai pham vi con nguoi (0-150)!")
else:
    tuoi = int(tuoi_input)
    if tuoi <= 0 or tuoi > 150:
        print("Loi: Ten khong hop le hoac Tuoi nam ngoai pham vi con nguoi (0-150)!")
    else:
        print("\n--- PHIEU KHAM BENH DIEN TU ---")
        print(f"Benh nhan: {ho_ten}")
        print(f"Tuoi: {tuoi}")
        
        if tuoi < 12:
            print("Ket qua phan luong: UU TIEN: Benh nhi - Chuyen thang phong kham Nhi")
        elif tuoi >= 65:
            print("Ket qua phan luong: UU TIEN: Nguoi cao tuoi - Ho tro xe lan, chuyen phong kham Lao Khoa")
        else:
            print("Ket qua phan luong: KHAM THUONG: Xep hang lay so thu tu va cho goi luot tai sanh")