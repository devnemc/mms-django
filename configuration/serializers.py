from rest_framework import serializers

from user.serializers import UserProfileSerializer
from .models import (
    WithHolding, Vat, SpCode, SubSpCode,
    Gfs, Currency, ExchangeRate, CollectionCenter, Fee
)

# will be addedd when needed
createBy = UserProfileSerializer(read_only=True)
updateBy = UserProfileSerializer(read_only=True)


class WithHoldingSerializer(serializers.ModelSerializer):
    class Meta:
        model = WithHolding
        fields = '__all__'


class VatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vat
        fields = '__all__'


class SpCodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpCode
        fields = '__all__'


class SubSpCodeSerializer(serializers.ModelSerializer):
    spCode = SpCodeSerializer(read_only=True)

    class Meta:
        model = SubSpCode
        fields = '__all__'


class GfsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gfs
        fields = '__all__'


class CurrencySerializer(serializers.ModelSerializer):
    class Meta:
        model = Currency
        fields = '__all__'


class ExchangeRateSerializer(serializers.ModelSerializer):
    currency = CurrencySerializer(read_only=True)

    class Meta:
        model = ExchangeRate
        fields = '__all__'


class CollectionCenterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CollectionCenter
        fields = '__all__'

class FeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fee
        fields = '__all__'
