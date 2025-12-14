from rest_framework.generics import CreateAPIView, ListAPIView, ListCreateAPIView, DestroyAPIView, UpdateAPIView, \
    RetrieveAPIView
from rest_framework.permissions import IsAuthenticated, BasePermission
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

from app1.models import Ticket
from app1.serializers import TicketSerializer, CustomTokenObtainPairSerializer


# Create your views here.

class IsAdmin(BasePermission):
    """
    Role based permission class. Check if user is admin or not.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role
            and request.user.role.role_name == 'admin'
        )

class IsClient(BasePermission):
    """
    Role based permission class. Check if user is client or not.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role
            and request.user.role.role_name == 'client'
        )

class IsClientAndOwner(BasePermission):
    """
    Role based permission class. Check if user is client or not.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role
            and request.user.role.role_name == 'client'
        )

    def has_object_permission(self, request, view, obj):
        return obj.client == request.user

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class ProductListAPIView(ListAPIView):
    permission_classes = [IsAuthenticated]

    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer

class ProductDetailAPIView(RetrieveAPIView):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer

class ProductCreateAPIView(CreateAPIView):
    permission_classes = [IsClient]

    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer

class ProductUpdateAPIView(UpdateAPIView):
    permission_classes = [IsAdmin]

    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer

class ProductDestroyAPIView(DestroyAPIView):
    permission_classes = [IsClientAndOwner]

    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer

