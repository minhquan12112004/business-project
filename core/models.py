from django.db import models

class Categories(models.Model):
    parent = models.ForeignKey('self', models.DO_NOTHING, blank=True, null=True)
    name = models.CharField(max_length=100)
    slug = models.CharField(unique=True, max_length=150)
    description = models.TextField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'categories'
        verbose_name_plural = 'Categories'
    
    def __str__(self):
        return self.name


class Users(models.Model):
    # Đây là bảng User riêng của hệ thống cũ, giữ lại để tham khảo hoặc dùng sau
    email = models.CharField(unique=True, max_length=255)
    password_hash = models.CharField(max_length=255)
    full_name = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=8, blank=True, null=True)
    is_active = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'users'
        verbose_name_plural = 'Users'

    def __str__(self):
        return self.full_name or self.email


class Products(models.Model):
    category = models.ForeignKey(Categories, models.DO_NOTHING, blank=True, null=True)
    name = models.CharField(max_length=255)
    slug = models.CharField(unique=True, max_length=255)
    sku = models.CharField(unique=True, max_length=50, blank=True, null=True)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(blank=True, null=True)
    specifications = models.JSONField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    is_published = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'products'
        verbose_name_plural = 'Products'

    def __str__(self):
        return self.name


class Orders(models.Model):
    user = models.ForeignKey(Users, models.DO_NOTHING, blank=True, null=True)
    shipping_name = models.CharField(max_length=100)
    shipping_address = models.TextField()
    shipping_phone = models.CharField(max_length=20)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2)
    status = models.CharField(max_length=9, blank=True, null=True)
    payment_method = models.CharField(max_length=11, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'orders'
        verbose_name_plural = 'Orders'

    def __str__(self):
        return f"Order #{self.id}"


class OrderItems(models.Model):
    order = models.ForeignKey(Orders, models.DO_NOTHING)
    product = models.ForeignKey(Products, models.DO_NOTHING, blank=True, null=True)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=15, decimal_places=2)

    class Meta:
        managed = True
        db_table = 'order_items'
        verbose_name_plural = 'Order Items'