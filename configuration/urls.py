from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import (
    WithHoldingViewSet, VatViewSet, SpCodeViewSet, SubSpCodeViewSet,
    GfsViewSet, CurrencyViewSet, ExchangeRateViewSet, CollectionCenterViewSet, FeeViewSet
)

router = DefaultRouter(trailing_slash=False)
router.register(r'withholdings', WithHoldingViewSet)
router.register(r'vats', VatViewSet)
router.register(r'spcodes', SpCodeViewSet)
router.register(r'subspcodes', SubSpCodeViewSet)
router.register(r'gfs', GfsViewSet)
router.register(r'currencies', CurrencyViewSet)
router.register(r'exchange-rates', ExchangeRateViewSet)
router.register(r'collection-centers', CollectionCenterViewSet)
router.register(r'fees', FeeViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
