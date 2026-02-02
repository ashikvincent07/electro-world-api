from rest_framework import serializers

from electronic_products.models import ElectronicProduct

from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User
        fields = ['username','email','password']
        extra_kwargs = {'password' : {'write_only' : True}}


    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class ElectronicProductSerializer(serializers.ModelSerializer):

    class Meta:

        model = ElectronicProduct
        fields = "__all__"
        extra_kwargs = {'owner' : {'read_only' : True}}