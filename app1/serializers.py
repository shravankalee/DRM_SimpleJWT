from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from app1.models import Ticket


class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = '__all__'

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        try:
            data = super().validate(attrs)
        except Exception:
            raise serializers.ValidationError({'msg': 'incorrect email or password'})

        data['username'] = self.user.username
        data['token'] = data['access']

        data.pop('access')
        data.pop('refresh')

        return data