from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from apps.notebooks.models import Notebook


class NotebookAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.notebook_data = {
            "title": "Test Notebook",
            "description": "This is a test notebook"
        }

    def test_create_notebook(self):
        url = reverse('notebook-list')
        response = self.client.post(url, self.notebook_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Notebook.objects.count(), 1)
        self.assertEqual(Notebook.objects.get().title, "Test Notebook")

    def test_list_notebooks(self):
        Notebook.objects.create(title="Notebook 1")
        Notebook.objects.create(title="Notebook 2")
        url = reverse('notebook-list')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_retrieve_notebook(self):
        notebook = Notebook.objects.create(title="Test Notebook")
        url = reverse('notebook-detail', kwargs={'pk': notebook.pk})
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['data']['title'], 'Test Notebook')

    def test_update_notebook(self):
        notebook = Notebook.objects.create(title="Old Title")
        url = reverse('notebook-detail', kwargs={'pk': notebook.pk})
        update_data = {"title": "New Title"}
        response = self.client.patch(url, update_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        notebook.refresh_from_db()
        self.assertEqual(notebook.title, "New Title")

    def test_delete_notebook(self):
        notebook = Notebook.objects.create(title="To Delete")
        url = reverse('notebook-detail', kwargs={'pk': notebook.pk})
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Notebook.objects.count(), 0)
