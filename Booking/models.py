from django.db import models

# Create your models here.

class House(models.Model):
    name = models.CharField(max_length=255, verbose_name="Назва будинку")
    info = models.TextField(max_length=1200, verbose_name="Інформація")
    address = models.CharField(max_length=100, verbose_name="Адреса")
    rooms_count = models.PositiveIntegerField(default=0, verbose_name="Кількість кімнат")
    people_count = models.PositiveIntegerField(default=0, verbose_name="Кількість осіб")
    square = models.PositiveIntegerField(default=0, verbose_name="Площа будинку")
    rating = models.PositiveIntegerField(default=0, verbose_name="Рейтинг")
    is_booked = models.BooleanField(default=False, verbose_name="Заброньовано")
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    country = models.CharField(max_length=50, verbose_name="Країна")
    price_by_day = models.PositiveIntegerField(default=0, verbose_name="Ціна за день")

    class Meta:
        verbose_name = "Будинок"
        verbose_name_plural = "Будинки"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.country} - {self.price_by_day}$ - {self.rating}"

class Client(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ім'я")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище")
    phone_number = models.CharField(max_length=20, verbose_name="Номер телефону", unique=True)
    email = models.EmailField(max_length=40, verbose_name="Електронна пошта", unique=True)
    age = models.PositiveIntegerField(default=0, verbose_name="Вік")
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Клієнт"
        verbose_name_plural = "Клієнти"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.first_name} - {self.last_name} - {self.phone_number}"

class Booking(models.Model):
    STATUS_CHOICES = [
        ("in_progress", "В обробці"),
        ("confirmed", "Підтвердженно"),
        ("canceled", "Скасовано"),
    ]
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Клієнт", related_name="bookings")
    house = models.ForeignKey(House, on_delete=models.CASCADE, related_name="booking_all", verbose_name="Будинок")
    arrival_date = models.DateField(verbose_name="Дата заїзду")
    departure_date = models.DateField(verbose_name="Дата виїзду")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="in_progress", verbose_name="Статус")
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)  

    class Meta:
        verbose_name = "Бронювання"
        verbose_name_plural = "Бронювання"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.client.first_name} - {self.client.last_name} - {self.house.name} - {self.status}"