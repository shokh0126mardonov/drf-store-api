from rest_framework import viewsets

from .models import Product
from .serializers import ProductSerializers, FilterSerializers


class ProductViewsets(viewsets.ModelViewSet):
    serializer_class = ProductSerializers

    def get_queryset(self):
        queryset = Product.objects.all()

        if self.action == 'list':
            filter_serializers = FilterSerializers(data=self.request.query_params)

            if filter_serializers.is_valid(raise_exception=True):

                name = filter_serializers.validated_data.get('name')
                category = filter_serializers.validated_data.get('category')
                min_price = filter_serializers.validated_data.get('min_price')
                max_price = filter_serializers.validated_data.get('max_price')
                stock = filter_serializers.validated_data.get('stock')
                created_at = filter_serializers.validated_data.get('created_at')

                if name is not None:
                    queryset = queryset.filter(name__icontains = name)

                if category is not None:
                    queryset = queryset.filter(category__icontains = category)

                if min_price is not None:
                    queryset = queryset.filter(price__gte=min_price)

                if max_price is not None:
                    queryset = queryset.filter(price__lte=max_price)

                if stock is not None:
                    queryset = queryset.filter(stock=stock)

                if created_at is not None:
                    queryset = queryset.filter(created_at=created_at)

        return queryset
