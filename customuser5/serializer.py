from rest_framework import serializers
from .models import CustomUsers


class CustomUserRegister(serializers.ModelSerializer):
    class Meta:
        model = CustomUsers
        fields = [
            'id','email','username','first_name','last_name','birth_date','password','created_at'
        ]
        read_only_fileds = ['id','created_at']

        def create(self,validated_data):
            user = CustomUsers.objects.create_user(**validated_data)
            return user

class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model = CustomUsers
        field = ['id','first_name','last_name','username','email','birth_date','age','password','created_at']

        
