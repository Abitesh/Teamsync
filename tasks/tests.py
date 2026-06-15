from django.test import TestCase
from django.urls import reverse
from .models import Task


class TaskTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(
            title="Test Task",
            description="Sample description",
            status="todo",
            priority="high",
        )

    def test_task_str(self):
        self.assertEqual(str(self.task), "Test Task")

    def test_task_list_view(self):
        url = reverse("tasks:task_list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Task")

    def test_task_create_view(self):
        url = reverse("tasks:task_create")
        data = {
            "title": "New Task",
            "description": "New description",
            "status": "todo",
            "priority": "medium",
            "due_date": "",
        }
        response = self.client.post(url, data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Task.objects.filter(title="New Task").exists())