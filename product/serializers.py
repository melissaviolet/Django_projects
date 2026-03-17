from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    name = serializers.CharField(required=True)
    code = serializers.CharField(required=True)

    class Meta:
        model = Product
        fields = '__all__'

    def validate_code(self, value):
        if Product.objects.filter(code=value).exists():
            raise serializers.ValidationError("Code must be unique")
        return value