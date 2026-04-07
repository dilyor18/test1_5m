from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = ["id", "created_at", "updated_at", "owner"]

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Минимум 3 символа")
        return value

    def validate_priority(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("1-5")
        return value

    def validate_status(self, value):
        if value not in ["todo", "in_progress", "done"]:
            raise serializers.ValidationError("Неверный статус")
        return value

    def validate(self, data):
        if self.instance is None:
            if data.get("status") == "done":
                raise serializers.ValidationError("Нельзя сразу done")
        return data
