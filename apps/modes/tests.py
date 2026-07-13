from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from apps.notebooks.models import Notebook
from apps.topics.models import Topic
from apps.modes.models import Mode, ModeResponse


class ModeAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.mode_data = {
            "title": "Summary",
            "slug": "summary",
            "description": "Generate summary",
            "continue_prompt": "Continue summarizing"
        }

    def test_create_mode(self):
        url = reverse('mode-list')
        response = self.client.post(url, self.mode_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Mode.objects.count(), 1)
        self.assertEqual(Mode.objects.get().title, "Summary")

    def test_list_modes(self):
        Mode.objects.create(title="Mode 1", slug="mode-1", continue_prompt="cp1")
        Mode.objects.create(title="Mode 2", slug="mode-2", continue_prompt="cp2")
        url = reverse('mode-list')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_retrieve_mode(self):
        mode = Mode.objects.create(title="Timeline", slug="timeline", continue_prompt="Continue timeline")
        url = reverse('mode-detail', kwargs={'pk': mode.pk})
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['data']['title'], "Timeline")

    def test_update_mode(self):
        mode = Mode.objects.create(title="Old Title", slug="old-slug", continue_prompt="cp")
        url = reverse('mode-detail', kwargs={'pk': mode.pk})
        update_data = {"title": "New Title"}
        response = self.client.patch(url, update_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        mode.refresh_from_db()
        self.assertEqual(mode.title, "New Title")

    def test_delete_mode(self):
        mode = Mode.objects.create(title="Delete Me", slug="delete-me", continue_prompt="cp")
        url = reverse('mode-detail', kwargs={'pk': mode.pk})
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Mode.objects.count(), 0)


class ModeResponseAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.notebook = Notebook.objects.create(title="Test Notebook")
        self.topic = Topic.objects.create(
            notebook=self.notebook,
            user_query="What is AI?",
            title="AI Overview"
        )
        self.mode = Mode.objects.create(
            title="Summary",
            slug="summary",
            continue_prompt="Continue"
        )
        self.mode_response_data = {
            "topic": str(self.topic.pk),
            "mode": str(self.mode.pk),
            "response": "AI is artificial intelligence"
        }

    def test_create_mode_response(self):
        url = reverse('mode-response-list')
        response = self.client.post(url, self.mode_response_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ModeResponse.objects.count(), 1)
        mode_response = ModeResponse.objects.get()
        self.assertEqual(mode_response.version, 1)

    def test_mode_response_version_increment(self):
        ModeResponse.objects.create(
            topic=self.topic,
            mode=self.mode,
            response="v1",
            version=1
        )
        url = reverse('mode-response-list')
        response = self.client.post(url, self.mode_response_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        mode_response = ModeResponse.objects.order_by('-version').first()
        self.assertEqual(mode_response.version, 2)

    def test_list_mode_responses(self):
        ModeResponse.objects.create(
            topic=self.topic, mode=self.mode, response="r1", version=1
        )
        ModeResponse.objects.create(
            topic=self.topic, mode=self.mode, response="r2", version=2
        )
        url = reverse('mode-response-list')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_retrieve_mode_response(self):
        mode_response = ModeResponse.objects.create(
            topic=self.topic, mode=self.mode, response="test", version=1
        )
        url = reverse('mode-response-detail', kwargs={'pk': mode_response.pk})
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['data']['response'], 'test')

    def test_update_mode_response(self):
        mode_response = ModeResponse.objects.create(
            topic=self.topic, mode=self.mode, response="old", version=1
        )
        url = reverse('mode-response-detail', kwargs={'pk': mode_response.pk})
        update_data = {"response": "new"}
        response = self.client.patch(url, update_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        mode_response.refresh_from_db()
        self.assertEqual(mode_response.response, "new")

    def test_delete_mode_response(self):
        mode_response = ModeResponse.objects.create(
            topic=self.topic, mode=self.mode, response="delete", version=1
        )
        url = reverse('mode-response-detail', kwargs={'pk': mode_response.pk})
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(ModeResponse.objects.count(), 0)
