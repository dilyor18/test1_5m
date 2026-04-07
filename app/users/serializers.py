from django.contrib.auth.models import User
from rest_framework import serializers

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "password"]

    def validate_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError("Минимум 8 символов")

        if not any(c.isdigit() for c in value):
            raise serializers.ValidationError("Нужны цифры")

        if not any(c.isalpha() for c in value):
            raise serializers.ValidationError("Нужны буквы")

        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
