import math

from rest_framework import viewsets
from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from utils.custom_response import CustomPagination
from .models import *
from .serializers import WithHoldingSerializer, VatSerializer, SpCodeSerializer, SubSpCodeSerializer, GfsSerializer, \
    CurrencySerializer, ExchangeRateSerializer, CollectionCenterSerializer, FeeSerializer


@extend_schema_view(
    list=extend_schema(tags=["Withholding APIs"]),
    retrieve=extend_schema(tags=["Withholding APIs"]),
    create=extend_schema(tags=["Withholding APIs"]),
    update=extend_schema(tags=["Withholding APIs"]),
    partial_update=extend_schema(tags=["Withholding APIs"]),
    destroy=extend_schema(tags=["Withholding APIs"]),
)
class WithHoldingViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = WithHolding.objects.all().order_by('-createdAt')
    serializer_class = WithHoldingSerializer
    pagination_class = CustomPagination

@extend_schema_view(
    list=extend_schema(tags=["VAT APIs"]),
    retrieve=extend_schema(tags=["VAT APIs"]),
    create=extend_schema(tags=["VAT APIs"]),
    update=extend_schema(tags=["VAT APIs"]),
    partial_update=extend_schema(tags=["VAT APIs"]),
    destroy=extend_schema(tags=["VAT APIs"]),
)
class VatViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Vat.objects.all().order_by('-createdAt')
    serializer_class = VatSerializer
    pagination_class = CustomPagination


@extend_schema_view(
    list=extend_schema(tags=["SP Code APIs"]),
    retrieve=extend_schema(tags=["SP Code APIs"]),
    create=extend_schema(tags=["SP Code APIs"]),
    update=extend_schema(tags=["SP Code APIs"]),
    partial_update=extend_schema(tags=["SP Code APIs"]),
    destroy=extend_schema(tags=["SP Code APIs"]),
)
class SpCodeViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = SpCode.objects.all().order_by('-createdAt')
    serializer_class = SpCodeSerializer
    pagination_class = CustomPagination


@extend_schema_view(
    list=extend_schema(tags=["Sub SP Code APIs"]),
    retrieve=extend_schema(tags=["Sub SP Code APIs"]),
    create=extend_schema(tags=["Sub SP Code APIs"]),
    update=extend_schema(tags=["Sub SP Code APIs"]),
    partial_update=extend_schema(tags=["Sub SP Code APIs"]),
    destroy=extend_schema(tags=["Sub SP Code APIs"]),
)
class SubSpCodeViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = SubSpCode.objects.select_related('spCode').all().order_by('-createdAt')
    serializer_class = SubSpCodeSerializer
    pagination_class = CustomPagination


@extend_schema_view(
    list=extend_schema(tags=["GFS APIs"]),
    retrieve=extend_schema(tags=["GFS APIs"]),
    create=extend_schema(tags=["GFS APIs"]),
    update=extend_schema(tags=["GFS APIs"]),
    partial_update=extend_schema(tags=["GFS APIs"]),
    destroy=extend_schema(tags=["GFS APIs"]),
)
class GfsViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Gfs.objects.all().order_by('-createdAt')
    serializer_class = GfsSerializer
    pagination_class = CustomPagination


@extend_schema_view(
    list=extend_schema(tags=["Currency APIs"]),
    retrieve=extend_schema(tags=["Currency APIs"]),
    create=extend_schema(tags=["Currency APIs"]),
    update=extend_schema(tags=["Currency APIs"]),
    partial_update=extend_schema(tags=["Currency APIs"]),
    destroy=extend_schema(tags=["Currency APIs"]),
)
class CurrencyViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Currency.objects.all().order_by('-createdAt')
    serializer_class = CurrencySerializer
    pagination_class = CustomPagination


@extend_schema_view(
    list=extend_schema(tags=["Exchange Rate APIs"]),
    retrieve=extend_schema(tags=["Exchange Rate APIs"]),
    create=extend_schema(tags=["Exchange Rate APIs"]),
    update=extend_schema(tags=["Exchange Rate APIs"]),
    partial_update=extend_schema(tags=["Exchange Rate APIs"]),
    destroy=extend_schema(tags=["Exchange Rate APIs"]),
)
class ExchangeRateViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = ExchangeRate.objects.select_related('currency').all().order_by('-createdAt')
    serializer_class = ExchangeRateSerializer
    pagination_class = CustomPagination


@extend_schema_view(
    list=extend_schema(tags=["Collection Center APIs"]),
    retrieve=extend_schema(tags=["Collection Center APIs"]),
    create=extend_schema(tags=["Collection Center APIs"]),
    update=extend_schema(tags=["Collection Center APIs"]),
    partial_update=extend_schema(tags=["Collection Center APIs"]),
    destroy=extend_schema(tags=["Collection Center APIs"]),
)
class CollectionCenterViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = CollectionCenter.objects.all().order_by('-createdAt')
    serializer_class = CollectionCenterSerializer
    pagination_class = CustomPagination

@extend_schema_view(
    list=extend_schema(tags=["Fee APIs"]),
    retrieve=extend_schema(tags=["Fee APIs"]),
    create=extend_schema(tags=["Fee APIs"]),
    update=extend_schema(tags=["Fee APIs"]),
    partial_update=extend_schema(tags=["Fee APIs"]),
    destroy=extend_schema(tags=["Fee APIs"]),
)
class FeeViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Fee.objects.filter(active=True).order_by('-created_at')
    serializer_class = FeeSerializer
    pagination_class = CustomPagination

