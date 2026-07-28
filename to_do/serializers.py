from rest_framework import serializers
from .models import Task
from django.utils import timezone


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            "id",
            "user",
            "title",
            "description",
            "status",
            "due_date",
            "priority",
        ]
        # this is because a user can not edit other users tasks
        read_only_fields = ["user"]

    def validate_due_date(self, due_date):
        if due_date and due_date < timezone.now():
            raise serializers.ValidationError(
                "the due date you entered can't be set in the paste"
            )
        return due_date
