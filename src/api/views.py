from rest_framework import views
from rest_framework.response import Response

class ProductAPIView(views.APIView):
    def get(self, request):
        return Response({"message": "Es el llamado a GET"})

    def post(self, request):
        return Response({"message": "Es el llamado a POST"})

    def put(self, request):
        return Response({"message": "Es el llamado a PUT"})

    def patch(self, request):
        return Response({"message": "Es el llamado a PATCH"})

    def delete(self, request):
        return Response({"message": "Es el llamado a DELETE"})