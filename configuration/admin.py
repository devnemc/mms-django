from django.contrib import admin

from .models import (
    WithHolding, Vat, SpCode, SubSpCode,
    Gfs, Currency, ExchangeRate, CollectionCenter, Fee, FeeCategory
)


# Admin for WithHolding model
@admin.register(WithHolding)
class WithHoldingAdmin(admin.ModelAdmin):
    """Admin interface for WithHolding entries"""
    list_display = ('name', 'code', 'rate', 'createdBy', 'createdAt')
    search_fields = ('name', 'code')
    list_filter = ('createdAt',)
    readonly_fields = ('uuid',)


# Admin for Vat model
@admin.register(Vat)
class VatAdmin(admin.ModelAdmin):
    """Admin interface for VAT entries"""
    list_display = ('name', 'code', 'rate', 'createdBy', 'createdAt')
    search_fields = ('name', 'code')
    list_filter = ('createdAt',)
    readonly_fields = ('uuid',)


# Admin for SpCode model
@admin.register(SpCode)
class SpCodeAdmin(admin.ModelAdmin):
    """Admin interface for Service Provider (SP) Codes"""
    list_display = ('spCode', 'createBy', 'createdAt')
    search_fields = ('spCode',)
    list_filter = ('createdAt',)
    readonly_fields = ('uuid',)


# Admin for SubSpCode model
@admin.register(SubSpCode)
class SubSpCodeAdmin(admin.ModelAdmin):
    """Admin interface for Sub SP Codes"""
    list_display = ('subSpCode', 'spCode', 'createBy', 'createdAt')
    search_fields = ('subSpCode',)
    list_filter = ('spCode', 'createdAt')
    readonly_fields = ('uuid',)


# Admin for GFS model
@admin.register(Gfs)
class GfsAdmin(admin.ModelAdmin):
    """Admin interface for GFS codes"""
    list_display = ('name', 'code', 'createBy', 'createdAt')
    search_fields = ('name', 'code')
    list_filter = ('createdAt',)
    readonly_fields = ('uuid',)


# Admin for Currency model
@admin.register(Currency)
class CurrencyAdmin(admin.ModelAdmin):
    """Admin interface for currency definitions"""
    list_display = ('name', 'code', 'createBy', 'createdAt')
    search_fields = ('name', 'code')
    list_filter = ('createdAt',)
    readonly_fields = ('uuid',)


# Admin for ExchangeRate model
@admin.register(ExchangeRate)
class ExchangeRateAdmin(admin.ModelAdmin):
    """Admin interface for currency exchange rates"""
    list_display = ('currency', 'rate', 'status', 'effectiveDate', 'createdAt')
    list_filter = ('currency', 'status', 'effectiveDate')
    search_fields = ('currency__name',)
    readonly_fields = ('uuid',)


# Admin for CollectionCenter model
@admin.register(CollectionCenter)
class CollectionCenterAdmin(admin.ModelAdmin):
    """Admin interface for collection centers"""
    list_display = ('name', 'abb', 'status', 'for_facility', 'createdAt')
    search_fields = ('name', 'abb')
    list_filter = ('status', 'for_facility')
    readonly_fields = ('uuid',)


@admin.register(FeeCategory)
class FeeCategoryAdmin(admin.ModelAdmin):
    pass


@admin.register(Fee)
class FeeAdmin(admin.ModelAdmin):
    list_display = (
        'code', 'name', 'gfs', 'amount', 'minimum', 'maximum', 'ttl',
        'active', 'created_at', 'create_by', 'updated_at', 'updated_by'
    )
    list_filter = ('active', 'gfs', 'create_by', 'updated_by')
    search_fields = ('code', 'name', 'description', 'gfs__name')
    readonly_fields = ('uuid', 'created_at', 'updated_at')

    fieldsets = (
        (None, {
            'fields': ('uuid', 'code', 'name', 'description', 'gfs', 'amount', 'active')
        }),
        ('Limits', {
            'fields': ('minimum', 'maximum', 'ttl')
        }),
        ('Audit Info', {
            'fields': ('create_by', 'created_at', 'updated_by', 'updated_at')
        }),
    )
