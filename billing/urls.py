from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import gepg_callback, send_test_gepg_bill, TestRequestBill, BillViewSet

router = DefaultRouter(trailing_slash=False)
router.register(r'bills', BillViewSet)
urlpatterns = [
    path("gepg/callback/bill-response", gepg_callback, name="gepg_callback"),
    path('gepg/send-bill/', send_test_gepg_bill, name='send_test_gepg_bill'),
    path('test-bill', TestRequestBill.as_view()),
    path(f'', include(router.urls)),
]