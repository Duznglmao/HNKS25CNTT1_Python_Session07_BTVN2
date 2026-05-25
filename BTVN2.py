"""
Chuỗi trong python có tính bất biến nên khi dùng .strip(), python tạo ra và trả về một chuỗi mới đã được
cắt khoảng trắng chứ không thay đổi giá trị của biến gốc

Chuỗi giao dịch đang được phân tách bằng ký tự |

transaction.split("-") hiện đang sai vì trong dữ liệu gốc không dùng dấu - để phân tách các trường thông tin

Khi tách sai ký tự phân cách, chuỗi giao dịch có thể bị giữ nguyên thành một phần tử duy nhất 
hoặc bị cắt sai ở các đoạn như PYTHON-01 làm dữ liệu bị lệch vị trí

Dùng .strip() cho từng phần sau khi split() vì sau khi tách, các phần tử vẫn có thể còn khoảng trắng thừa ở đầu và cuối

Chuyển amount từ kiểu chuỗi sang kiểu số trước khi định dạng tiền tệ vì thao tác này 
chỉ áp dụng cho kiểu dữ liệu số như int hoặc float
"""

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())  
status = parts[3].strip().upper()

print(
    f"Học viên: {student_name}\n"
    f"Khóa học: {course_code}\n"
    f"Số tiền: {amount:,}\n"
    f"Trạng thái: {status}\n"
)
