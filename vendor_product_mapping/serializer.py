from rest_framework import serializers
from .models import VendorProductMapping

class VendorProductMappingSerializer(serializers.ModelSerializer):

    class Meta:
        model = VendorProductMapping
        fields = '__all__'

    def validate(self, data):
        vendor = data.get('vendor')
        product = data.get('product')

        if VendorProductMapping.objects.filter(
            vendor=vendor,
            product=product
        ).exists():
            raise serializers.ValidationError(
                "This vendor-product mapping already exists"
            )
        return data