from rest_framework import serializers
from .models import CustomUsers
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError 
from rest_framework.authentication import authenticate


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

        

class LoginSerializer(serializers.ModelSerializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, attrs):
        user=authenticate(
            username = attrs['username'],
            password = attrs['password']
        )

        if not user:
            raise serializers.ValidationError('username yoki password xato')

        refresh = RefreshToken.for_user(user)
        return{
            'refresh':str(refresh),
            'access': str(refresh.access_token),
            'email': user.email
        }

class RefreshTokenSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        refresh_token = attrs.get('refresh')

        try:
            token = RefreshToken(refresh_token)
            return {
                'access':str(token.access_token),
                'refresh':str(refresh_token)
            }

        except TokenError:
            raise serializers.ValidationError({'refresh': 'Invalid '})

