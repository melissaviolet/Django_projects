from rest_framework import serializers
from .models import Vendor

class VendorSerializer(serializers.ModelSerializer):
    name = serializers.CharField(required=True)
    code = serializers.CharField(required=True)

    class Meta:
        model = Vendor
        fields = '__all__'

    def validate_code(self, value):
        if Vendor.objects.filter(code=value).exists():
            raise serializers.ValidationError("Code must be unique")
        return value