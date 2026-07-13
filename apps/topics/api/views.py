from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from apps.topics.controllers import TopicController


class TopicListCreateAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return TopicController.list(request)

    def post(self, request):
        return TopicController.create(request.data)


class TopicRetrieveUpdateDestroyAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        return TopicController.retrieve(pk)

    def put(self, request, pk):
        return TopicController.update(pk, request.data)

    def patch(self, request, pk):
        return TopicController.update(pk, request.data)

    def delete(self, request, pk):
        return TopicController.delete(pk)
