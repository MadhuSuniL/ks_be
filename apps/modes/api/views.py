from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from apps.modes.controllers import ModeController, ModeResponseController


class ModeListCreateAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return ModeController.list(request)

    def post(self, request):
        return ModeController.create(request.data)


class ModeRetrieveUpdateDestroyAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        return ModeController.retrieve(pk)

    def put(self, request, pk):
        return ModeController.update(pk, request.data)

    def patch(self, request, pk):
        return ModeController.update(pk, request.data)

    def delete(self, request, pk):
        return ModeController.delete(pk)


class ModeResponseListCreateAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return ModeResponseController.list(request)

    def post(self, request):
        return ModeResponseController.create(request.data)


class ModeResponseRetrieveUpdateDestroyAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        return ModeResponseController.retrieve(pk)

    def put(self, request, pk):
        return ModeResponseController.update(pk, request.data)

    def patch(self, request, pk):
        return ModeResponseController.update(pk, request.data)

    def delete(self, request, pk):
        return ModeResponseController.delete(pk)
