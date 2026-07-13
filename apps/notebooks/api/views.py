from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from apps.notebooks.controllers import NotebookController


class NotebookListCreateAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return NotebookController.list(request)

    def post(self, request):
        return NotebookController.create(request.data)


class NotebookRetrieveUpdateDestroyAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        return NotebookController.retrieve(pk)

    def put(self, request, pk):
        return NotebookController.update(pk, request.data)

    def patch(self, request, pk):
        return NotebookController.update(pk, request.data)

    def delete(self, request, pk):
        return NotebookController.delete(pk)
