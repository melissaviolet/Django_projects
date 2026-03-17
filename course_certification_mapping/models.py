from django.db import models

class CourseCertificationMapping(models.Model):
    course = models.ForeignKey('course.Course', on_delete=models.CASCADE)
    certification = models.ForeignKey('certification.Certification', on_delete=models.CASCADE)
    primary_mapping = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
