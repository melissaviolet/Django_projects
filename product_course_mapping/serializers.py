from rest_framework import serializers
from .models import ProductCourseMapping

class ProductCourseMappingSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductCourseMapping
        fields = '__all__'

    def validate(self, data):
        product = data.get('product')
        course = data.get('course')
        primary = data.get('primary_mapping')

        #Duplicate checking
        queryset = ProductCourseMapping.objects.filter(
            product=product,
            course=course
        )
        # Exclude current instance during update
        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)

        if queryset.exists():
            raise serializers.ValidationError("Duplicate mapping not allowed")
        
        #Primary mapping check
        if primary:
            if ProductCourseMapping.objects.filter(
                product=product,
                primary_mapping = True
            ).exists():
                raise serializers.ValidationError(
                    "Product already has a primary product"
                )
        
        return data