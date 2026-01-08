from django.contrib import admin
from testapp.models import Product
# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display=['pid','pname','price','insurance','mfg','category']

admin.site.register(Product,ProductAdmin)
