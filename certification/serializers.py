from rest_framework import serializers
from .models import Certification

class CertificationSerializer(serializers.ModelSerializer):
    name = serializers.CharField(required=True)
    code = serializers.CharField(required=True)

    class Meta:
        model = Certification
        fields = '__all__'

    def validate_code(self, value):
        if Certification.objects.filter(code=value).exists():
            raise serializers.ValidationError("Code must be unique")
        return value