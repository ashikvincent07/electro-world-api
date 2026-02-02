from django.shortcuts import render
from django.shortcuts import get_object_or_404, get_list_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import authentication, permissions

from electronic_products.models import ElectronicProduct
from electronic_products.serializers import ElectronicProductSerializer, UserSerializer

class UserSignUpView(APIView):

    def post(self, request, *args, **kwargs):

        data = request.data

        serializer_instance = UserSerializer(data=data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data, status=status.HTTP_201_CREATED)
        
        else:

            return Response(data=serializer_instance.errors, status=status.HTTP_400_BAD_REQUEST)
        

class ElectronicProductCreateListView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):

        data = request.data

        serializer_instance = ElectronicProductSerializer(data=data)

        if serializer_instance.is_valid():

            serializer_instance.save(owner=request.user)

            return Response(data=serializer_instance.data, status=status.HTTP_201_CREATED)
        
        else:

            return Response(data=serializer_instance.errors, status=status.HTTP_400_BAD_REQUEST)
        
    

    def get(self, request, *args, **kwargs):

        qs = get_list_or_404(ElectronicProduct, owner=request.user)

        serializer_instance = ElectronicProductSerializer(qs, many=True)

        return Response(data=serializer_instance.data, status=status.HTTP_200_OK)


class ElectronicProductRetrievUpdateView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def put(self, request, *args, **kwargs):

        data = request.data

        product_obj = get_object_or_404(ElectronicProduct, id=kwargs.get("pk"))

        if product_obj.owner != request.user:

            raise Response(status=status.HTTP_403_FORBIDDEN)

        serializer_instance = ElectronicProductSerializer(data=data, instance=product_obj)

        if serializer_instance.is_valid():

            serializer_instance.save()

        return Response(data=serializer_instance.data)
    
    def get(self, request, *args, **kwargs):

        product_obj = get_object_or_404(ElectronicProduct, id=kwargs.get("pk"))

        if product_obj.owner != request.user:

            return Response(status=status.HTTP_403_FORBIDDEN)

        serializer_instance = ElectronicProductSerializer(product_obj)

        return Response(data=serializer_instance.data)


class ElectronicProductDeleteView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAdminUser]

    def delete(self, request, *args, **kwargs):

        product_obj = get_object_or_404(ElectronicProduct, id=kwargs.get("pk"))

        product_obj.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)