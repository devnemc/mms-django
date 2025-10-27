from dj_rest_auth.views import LoginView
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from configuration.views import CustomPagination
from .models import User
from .serializers import UserProfileSerializer


class CustomLoginView(LoginView):
    """
    Custom login view that returns user data and token
    """

    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)

        # Only process successful response
        if response.status_code == 200:
            user_data = UserProfileSerializer(self.user, context=self.get_serializer_context()).data
            token = response.data.get('access_token') or response.data.get('access')

            data = {
                "token": token,
                "id": user_data.get("id"),
                "username": user_data.get("username"),
                "email": user_data.get("email"),
                "roles": user_data.get("role"),
                "permissions": user_data.get("permissions"),
            }
            return Response({
                "success": True,
                "message": "Login successful",
                "data": data
            })

        return response


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [AllowAny]
    pagination_class = CustomPagination
