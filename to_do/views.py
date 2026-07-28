from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer
from django.db.models import Case, When, Value, IntegerField, F


class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):  # returns all task that belongs to the logged in user
        user_tasks = Task.objects.filter(user=self.request.user)
        ranked_tasks = user_tasks.annotate(
            priority_rank=Case(
                When(priority="High", then=Value(1)),
                When(priority="Medium", then=Value(2)),
                When(priority="Low", then=Value(3)),
                default=Value(4),
                output_field=IntegerField(),
            )
        )
        return ranked_tasks.order_by(
            F("due_date").asc(nulls_last=True), "priority_rank"
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)
