from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Certification
from .serializers import CertificationSerializer

class CertificationListCreateAPIView(APIView):

    def get(self, response):
        certifications = Certification.objects.all()
        serializer = CertificationSerializer(certifications, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        serializer = CertificationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CertificationDetailAPIView(APIView):
    def get_object(self, pk):
        try:
            return Certification.objects.get(pk=pk)
        except Certification.DoesNotExist:
            return None
        
    def get(self,request,pk):
        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=404)
        
        serializer = CertificationSerializer(certification)
        return Response(serializer.data, status=200)
    
    def put(self,request,pk):
        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=404)
        
        serializer = CertificationSerializer(certification,data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors, status=400)
    
    def patch(self, request, pk):
        certification =self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=404)
        
        certification.delete()
        return Response({"message": "Deleted successfully"}, status=204)


