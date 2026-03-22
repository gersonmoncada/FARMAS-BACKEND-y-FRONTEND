from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Lote

@receiver(post_save, sender=Lote)
@receiver(post_delete, sender=Lote)
def actualizar_stock_producto(sender, instance, **kwargs):
    producto = instance.producto
    # Calculate the total stock by summing available quantity from all lots
    stock_total = sum(lote.cantidad_disponible for lote in producto.lotes.all())
    
    # Update the cache field
    if producto.stock_actual != stock_total:
        producto.stock_actual = stock_total
        producto.save(update_fields=['stock_actual'])
