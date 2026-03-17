from rest_framework import serializers
from .models import VendorProductMapping

class VendorProductMappingSerializer(serializers.ModelSerializer):

    class Meta:
        model = VendorProductMapping
        fields = '__all__'

    def validate(self, data):
        vendor = data.get('vendor')
        product = data.get('product')
        primary = data.get('primary_mapping')

        #Duplicate checking
        queryset = VendorProductMapping.objects.filter(
            vendor=vendor,
            product=product
        )
        # Exclude current instance during update
        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)

        if queryset.exists():
            raise serializers.ValidationError("Duplicate mapping not allowed")
        
        #Primary mapping check
        if primary:
            if VendorProductMapping.objects.filter(
                vendor=vendor,
                primary_mapping = True
            ).exists():
                raise serializers.ValidationError(
                    "Vendor already has a primary product"
                )
        
        return data