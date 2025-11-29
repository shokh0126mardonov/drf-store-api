from rest_framework import serializers

from .models import Product

class ProductSerializers(serializers.ModelSerializer):
        class Meta:
            model = Product
            fields = '__all__'


class FilterSerializers(serializers.Serializer):
    name = serializers.CharField(max_length=128,required=False)
    category = serializers.CharField(max_length=50,required=False)
    min_price = serializers.DecimalField(max_digits=5,decimal_places=2,required = False)
    max_price = serializers.DecimalField(max_digits=5,decimal_places=2,required = False)
    stock = serializers.IntegerField(default=0,required = False)
    created_at = serializers.DateTimeField(required = False)

