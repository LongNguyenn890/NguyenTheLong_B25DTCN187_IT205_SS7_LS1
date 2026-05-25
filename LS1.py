# student_name.strip() không làm thay đổi trực tiếp biến student_name vì câu lệnh này mới chỉ tạo ra chuỗi mới nhưng chưa gán lại vào biến
# student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại vì câu lệnh này chỉ viết hoa, để muốn loại bỏ khoảng trắng ở đầu và cuối cần gán vào biến và dùng strip()
# student_code.upper() không làm mã học viên chuyển thành chữ hoa vì student code chưa được cập nhật hoặc gán giá trị
# email.lower() không làm email chuyển thành chữ thường vì đây mới chỉ tạo ra chuỗi mới chứ chưa gán vào biến

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name_format = student_name.strip().title()

student_code_format = student_code.strip().upper()

email_format = email.strip().lower()


print("Họ tên:", student_name_format)
print("Mã học viên:", student_code_format)
print("Email:", email_format)
