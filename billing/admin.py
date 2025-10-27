# Register your models here.
from django.contrib import admin

from .models import BillHeaderConfig, PayPlan, PayLimTyp, BillPayOpt, PayType, Bill, BillItem


class BaseCodeNameAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'createAt', 'updateAt')
    search_fields = ('code', 'name')
    readonly_fields = ('createAt', 'updateAt')
    ordering = ('code',)


@admin.register(PayPlan)
class PayPlanAdmin(BaseCodeNameAdmin):
    pass


@admin.register(PayLimTyp)
class PayLimTypAdmin(BaseCodeNameAdmin):
    pass


@admin.register(BillPayOpt)
class BillPayOptAdmin(BaseCodeNameAdmin):
    pass


@admin.register(PayType)
class PayTypeAdmin(BaseCodeNameAdmin):
    pass


@admin.register(BillHeaderConfig)
class BillHeaderConfigAdmin(admin.ModelAdmin):
    list_display = (
        'req_id',
        'sp_group_code',
        'system_code',
        'bill_type',
        'pay_type',
        'is_active',
        'created_at',
    )
    list_filter = ('is_active', 'bill_type', 'pay_type')
    search_fields = ('req_id', 'sp_group_code', 'system_code')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {
            'fields': (
                'req_id',
                'sp_group_code',
                'sp_code',
                'system_code',
                'bill_type',
                'pay_type',
                'is_active',
            )
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )


@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = (
        'bill_id', 'cust_name', 'bill_amt', 'currency', 'status', 'bill_gen_dt', 'bill_expr_dt'
    )
    list_filter = ('status', 'currency', 'bill_gen_dt', 'bill_expr_dt')
    search_fields = ('bill_id', 'cust_name', 'payer', 'sp_code', 'sp_grp_code')
    readonly_fields = ('created_at', 'updated_at', 'bill_gen_dt')

    fieldsets = (
        ('Basic Info', {
            'fields': ('bill_id', 'cust_name', 'payer', 'bill_desc')
        }),
        ('Codes & Types', {
            'fields': ('sp_code', 'sp_grp_code', 'coll_cent_code', 'pay_typ', 'bill_typ')
        }),
        ('Financial Details', {
            'fields': ('currency', 'exchange_rate', 'bill_amt', 'bill_eqv_amt', 'min_pay_amt', 'ccy')
        }),
        ('Validity & Timing', {
            'fields': ('time_to_live', 'bill_gen_dt', 'bill_expr_dt')
        }),
        ('Extra Metadata', {
            'fields': ('status', 'renewable', 'renewed', 'created_at', 'updated_at')
        }),
    )

@admin.register(BillItem)
class BillItemAdmin(admin.ModelAdmin):
    list_display = (
        'bill', 'bill_item_ref', 'gfs_code', 'sub_sp_code', 'quantity',
        'bill_item_amount', 'bill_item_eqv_amount', 'use_item_ref_on_pay',
        'collection_sp', 'created_at'
    )
    list_filter = ('use_item_ref_on_pay', 'created_at')
    search_fields = ('bill_item_ref', 'gfs_code', 'sub_sp_code', 'collection_sp', 'ref_bill_id')
    readonly_fields = ('created_at',)