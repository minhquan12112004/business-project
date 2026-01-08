
# Register your models here.
from django.contrib import admin
# Dấu chấm . nghĩa là "lấy từ thư mục hiện tại"
from .models import Users, Products, Categories, Orders, OrderItems

# Đăng ký các bảng để quản lý
admin.site.register(Users)
admin.site.register(Products)
admin.site.register(Categories)
admin.site.register(Orders)
admin.site.register(OrderItems)