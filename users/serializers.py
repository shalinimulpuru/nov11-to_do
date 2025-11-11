from rest_framework import serializers
from .models import Users



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields ='__all__'


def validate(self,attrs):
    if attrs['phone_number']>10 and attrs['role']=='admin':
        return serializers.ValidationError("INVALID profile")
    return attrs       




        # user object ni json loki convert chesthundhi 