from rest_framework import serializers
from .models import CourseCertificationMapping

class CourseCertificationMappingSerializer(serializers.ModelSerializer):

    class Meta:
        model = CourseCertificationMapping
        fields = '__all__'

    def validate(self, data):
        course = data.get('course')
        certification = data.get('certification')
        primary = data.get('primary_mapping')

        #Duplicate checking
        queryset = CourseCertificationMapping.objects.filter(
            course=course,
            certification=certification
        )
        # Exclude current instance during update
        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)

        if queryset.exists():
            raise serializers.ValidationError("Duplicate mapping not allowed")
        
        #Primary mapping check
        if primary:
            if CourseCertificationMapping.objects.filter(
                course=course,
                primary_mapping = True
            ).exists():
                raise serializers.ValidationError(
                    "Course already has a primary product"
                )
        
        return data