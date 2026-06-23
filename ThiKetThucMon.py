from tabulate import tabulate
class Salesperson():
    def __init__(self,id,name,base_salary,sales_amount,commission_rate):
        self.id = id
        self.name = name
        self.base_salary = base_salary
        self.sales_amount = sales_amount
        self.commission_rate = commission_rate
        self.commission_amount = self.calculate_commission()
        self.total_income = self.calculate_income()
        self.income_type = self.classify_income()
    def calculate_commission(self):
        return (self.sales_amount*self.commission_rate)/100
    def calculate_income(self):
        return (self.base_salary + self.commission_amount)
    def classify_income(self):
        if self.total_income >= 30000000:
            return "Xuất sắc"
        elif self.total_income >= 15000000:
            return "Khá"
        elif self.total_income >= 8000000:
            return "Trung bình"
        else:
            return "Thấp"
class SalespersonManager():
    def __init__(self):
        self.salespersons = []
    def add_salesperson(self):
        id_input = input("Nhập mã nhân viên: ").strip().upper()
        while id_input == "":
            print("Mã nhân viên không được để trống")
            id_input = input("Nhập mã nhân viên: ").strip().upper()
        valid = True
        for emp in self.salespersons:
            if emp.id == id_input:
                print("Mã nhân viên đã tồn tại")
                valid = False
                break 
        if valid == True:
            name_input = input("Nhập tên nhân viên: ").strip().title()
            while name_input == "":
                print("Họ tên không được để trống")
                name_input = input("Nhập tên nhân viên: ").strip().title()
            while True:
                try:
                    base_salary_input = int(input("Nhập lương cứng của nhân viên: "))
                    if not base_salary_input >= 0:
                        print("Lương phải lớn hơn hoặc bằng 0")
                        continue
                except ValueError:
                    print("Lương không hợp lệ")
                else:
                    break
            while True:
                try:
                    sales_amount_input = int(input("Nhập doanh thu bán hàng: "))
                    if not sales_amount_input >= 0:
                        print("Doanh thu phải lớn hơn hoặc bằng 0")
                        continue
                except ValueError:
                    print("Doanh thu không hợp lệ")
                else:
                    break
            while True:
                try:
                    commission_rate_input = float(input("Nhập tỷ lệ hoa hồng: "))
                    if not (commission_rate_input >= 0 and commission_rate_input <= 100):
                        print("Tỷ lệ hoa hồng phải từ 0 - 100")
                        continue
                except ValueError:
                    print("Tỷ lệ hoa hồng không hợp lệ")
                else:
                    break
            new_emp = Salesperson(id_input,name_input,base_salary_input,sales_amount_input,commission_rate_input)
            self.salespersons.append(new_emp)
            print("Thêm nhân viên bán hàng thành công")
    def show_all(self):
        if len(self.salespersons) == 0:
            print("Danh sách nhân viên bán hàng đang rỗng!")
        else:
            data = []
            for emp in self.salespersons:
                data.append([emp.id,emp.name,emp.base_salary,emp.sales_amount,emp.commission_rate,emp.commission_amount,emp.total_income,emp.income_type])
            print(tabulate(data,headers=["Mã NV","Họ tên","Lương cứng","Doanh thu bán hàng","Tỷ lệ hoa hồng","Tiền hoa hồng","Tổng thu nhập","Phân loại"],tablefmt="grid"))
    def update_salesperson(self):
        id_update = input("Nhập mã nhân viên cần cập nhật: ").strip().upper()
        while id_update == "":
            print("Mã nhân viên không được để trống")
            id_update = input("Nhập mã nhân viên cần cập nhật: ").strip().upper()
        valid = False
        for index,emp in enumerate(self.salespersons):
            if emp.id == id_update:
                while True:
                    try:
                        base_salary_update = int(input("Nhập lương cứng bạn muốn cập nhật: "))
                        if not base_salary_update >= 0:
                            print("Lương phải lớn hơn hoặc bằng 0")
                            continue
                    except ValueError:
                        print("Lương không hợp lệ")
                    else:
                        break
                while True:
                    try:
                        sales_amount_update = int(input("Nhập doanh thu bán hàng bạn muốn cập nhật: "))
                        if not sales_amount_update >= 0:
                            print("Doanh thu phải lớn hơn hoặc bằng 0")
                            continue
                    except ValueError:
                        print("Doanh thu không hợp lệ")
                    else:
                        break
                while True:
                    try:
                        commission_rate_update = float(input("Nhập tỷ lệ hoa hồng mới bạn muốn cập nhật: "))
                        if not (commission_rate_update >= 0 and commission_rate_update <= 100):
                            print("Tỷ lệ hoa hồng phải từ 0 - 100")
                            continue
                    except ValueError:
                        print("Tỷ lệ hoa hồng không hợp lệ")
                    else:
                        break
                self.salespersons[index] = Salesperson(id_update,emp.name,base_salary_update,sales_amount_update,commission_rate_update)
                print("Cập nhật nhân viên thành công")
                valid = True
                break
        if valid == False:
            print("Không tìm thấy nhân viên bán hàng cần cập nhật!")
    def delete_salesperson(self):
        id_delete = input("Nhập mã nhân viên cần xóa: ").strip().upper()
        while id_delete == "":
            print("Mã nhân viên không được để trống")
            id_delete = input("Nhập mã nhân viên cần xóa: ").strip().upper()
        valid = False
        for index,emp in enumerate(self.salespersons):
            if emp.id == id_delete:
                confirm_delete = input("Bạn có chắc muốn xóa nhân viên bán hàng này không? (Y/N): ").strip().lower()
                if confirm_delete == "y":
                    self.salespersons.pop(index)
                    print("Xóa thành công nhân viên")
                    valid = True
                    break
                elif confirm_delete == "n":
                    print("Đã hủy thao tác")
                    valid = True
                    break
                else:
                    print("Lựa chọn không hợp lệ")
                    valid = True
                    break
        if valid == False:
            print("Không tìm thấy nhân viên bán hàng cần cập nhật")
    def search_salesperson(self):
        search_name = input("Nhập tên nhân viên bạn muốn tìm kiếm: ").strip().lower()
        count = 0
        data = []
        print("Kết quả tìm kiếm")
        for emp in self.salespersons:
            if search_name in emp.name.lower():
                data.append([emp.id,emp.name,emp.base_salary,emp.sales_amount,emp.commission_rate,emp.commission_amount,emp.total_income,emp.income_type])
                count += 1
        if count == 0:
            print("Không tìm thấy kết quả trùng khớp")
        else:
            print(tabulate(data,headers=["Mã NV","Họ tên","Lương cứng","Doanh thu bán hàng","Tỷ lệ hoa hồng","Tiền hoa hồng","Tổng thu nhập","Phân loại"],tablefmt="grid"))
def main():
    salesperson = SalespersonManager()
    while True:
        choose = input("""================ MENU ================
1. Hiển thị danh sách nhân viên bán hàng
2. Thêm nhân viên bán hàng mới
3. Cập nhật nhân viên bán hàng
4. Xóa nhân viên bán hàng
5. Tìm kiếm nhân viên bán hàng
6. Thoát
=====================================
Nhập lựa chọn của bạn: """).strip()
        if choose == "1":
            salesperson.show_all()
            print()
        elif choose == "2":
            salesperson.add_salesperson()
            print()
        elif choose == "3":
            salesperson.update_salesperson()
            print()
        elif choose == "4":
            salesperson.delete_salesperson()
            print()
        elif choose == "5":
            salesperson.search_salesperson()
            print()
        elif choose == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý nhân viên bán hàng!")
            break
        else:
            print("Lựa chọn không hợp lệ")
if __name__ == "__main__":
    main()
        
