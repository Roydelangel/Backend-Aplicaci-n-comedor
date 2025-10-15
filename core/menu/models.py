from django.db import models
from django.dispatch import receiver
from django.core.exceptions import ValidationError
from django.db.models.signals import post_save, post_delete, pre_save


class Menu(models.Model):
    DESAYUNO = "Desayuno"
    ALMUERZO = "Almuerzo"
    COMIDA = "Comida"

    MENU_TYPES = [
        (DESAYUNO, "Desayuno"),
        (ALMUERZO, "Almuerzo"),
        (COMIDA, "Comida"),
    ]

    schedule = models.CharField(max_length=10, choices=MENU_TYPES)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateField(auto_now_add=True)

    def update_total_price(self):
        total = self.menu_items.aggregate(models.Sum("price"))["price__sum"] or 0.00
        self.total_price = total
        self.save()

    def __str__(self):
        return f"{self.created_at} - {self.schedule} - ${self.total_price} ID: {self.id}"
    
    class Meta:
        unique_together = ('schedule', 'created_at')


class MenuItem(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, related_name="menu_items")

    def clean(self):
        if self.price < 0:
            raise ValidationError("El precio de un item no puede ser negativo.")
    def clean(self):
        if self.price == 0:
            raise ValidationError("El precio de un item no puede ser cero.")
        
    def __str__(self):
        return f"{self.name} - ${self.price} ({self.menu.schedule})"


@receiver(post_save, sender=MenuItem)
@receiver(post_delete, sender=MenuItem)
def update_menu_total_price(sender, instance, **kwargs):
    instance.menu.update_total_price()


@receiver(pre_save, sender=Menu)
def validate_menu(sender, instance, **kwargs):
    instance.clean()
