from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from apps.notebooks.models import Notebook
from apps.topics.models import Topic


class TopicAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.notebook = Notebook.objects.create(title="Test Notebook")
        self.topic_data = {
            "notebook": str(self.notebook.pk),
            "user_query": "What is AI?",
            "title": "AI Overview"
        }

    def test_create_topic(self):
        url = reverse('topic-list')
        response = self.client.post(url, self.topic_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Topic.objects.count(), 1)
        self.assertEqual(Topic.objects.get().title, "AI Overview")

    def test_list_topics(self):
        Topic.objects.create(
            notebook=self.notebook,
            user_query="Q1",
            title="Topic 1"
        )
        Topic.objects.create(
            notebook=self.notebook,
            user_query="Q2",
            title="Topic 2"
        )
        url = reverse('topic-list')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_retrieve_topic(self):
        topic = Topic.objects.create(
            notebook=self.notebook,
            user_query="What is ML?",
            title="ML Overview"
        )
        url = reverse('topic-detail', kwargs={'pk': topic.pk})
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['data']['title'], 'ML Overview')

    def test_update_topic(self):
        topic = Topic.objects.create(
            notebook=self.notebook,
            user_query="Old Query",
            title="Old Title"
        )
        url = reverse('topic-detail', kwargs={'pk': topic.pk})
        update_data = {"title": "New Title"}
        response = self.client.patch(url, update_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        topic.refresh_from_db()
        self.assertEqual(topic.title, "New Title")

    def test_delete_topic(self):
        topic = Topic.objects.create(
            notebook=self.notebook,
            user_query="To Delete",
            title="Delete Me"
        )
        url = reverse('topic-detail', kwargs={'pk': topic.pk})
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Topic.objects.count(), 0)
