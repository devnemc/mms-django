import uuid
from datetime import datetime, timedelta

from django.core.exceptions import ValidationError
from django.db import models


class BaseCodeNameModel(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    createAt = models.DateTimeField(auto_now_add=True)
    updateAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.code} - {self.name}"

    class Meta:
        unique_together = ('code', 'name')


class PayPlan(BaseCodeNameModel):
    pass


class PayLimTyp(BaseCodeNameModel):
    pass


class BillPayOpt(BaseCodeNameModel):
    pass


class PayType(BaseCodeNameModel):
    pass


# Create your models here.
class BillHeaderConfig(models.Model):
    BILL_TYPE_CHOICES = [
        (1, "Normal Bill"),
        (2, "Combined Bill"),
    ]
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    req_id = models.CharField("ReqId", max_length=100, help_text="Unique request ID (e.g., SP20210205130219)")
    sp_group_code = models.CharField("SpGrpCode", max_length=50, help_text="SP Group Code (e.g., SP99128)")
    sp_code = models.CharField("SpCode", max_length=50, help_text="SP Code (e.g., SP19944)")
    system_code = models.CharField("SysCode", max_length=50, help_text="System Code (e.g., SYS001)")
    bill_type = models.PositiveSmallIntegerField("BillTyp", choices=BILL_TYPE_CHOICES, default=1)
    pay_type = models.ForeignKey(PayType, on_delete=models.RESTRICT)

    is_active = models.BooleanField(
        default=True,
        help_text="Only one active config should be used when generating XML."
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.is_active:
            existing = BillHeaderConfig.objects.filter(is_active=True).exclude(pk=self.pk)
            if existing.exists():
                raise ValidationError("Only one BillHeaderConfig can be active at a time.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Config: {self.req_id} | {self.sp_group_code} | Active: {self.is_active}"


class GePGSuccessResponse(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    res_id = models.CharField(max_length=100)
    req_id = models.CharField(max_length=100)
    group_bill_id = models.CharField(max_length=100)
    customer_control_number = models.CharField(max_length=50)
    bill_id = models.CharField(max_length=100)
    bill_control_number = models.CharField(max_length=50)
    response_status = models.CharField(max_length=5)
    response_status_code = models.CharField(max_length=10)
    response_status_desc = models.CharField(max_length=255)
    bill_status_code = models.CharField(max_length=10)
    bill_status_desc = models.CharField(max_length=255)
    is_success = models.BooleanField(default=False)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"GePG Response: {self.bill_id} -> {self.bill_control_number}"


class Bill(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    # Logged values (not relations) done
    collection_center = models.CharField(max_length=100)
    currency = models.CharField(max_length=50)
    exchange_rate = models.DecimalField(max_digits=20, decimal_places=6)
    vat = models.CharField(max_length=100)
    withholding = models.CharField(max_length=100)

    # status
    renewable = models.BooleanField(default=False)
    renewed = models.BooleanField(default=False)
    type = models.PositiveSmallIntegerField(default=0)
    status = models.PositiveSmallIntegerField(default=0)

    payer = models.CharField(max_length=100)  # Store payer name or ID directly

    # Header info
    req_id = models.UUIDField(unique=True, editable=False)
    sys_code = models.CharField(max_length=50)
    bill_typ = models.PositiveSmallIntegerField(default=1)
    pay_typ = models.CharField(max_length=100)

    grp_bill_id = models.CharField(max_length=100)
    bill_id = models.CharField(max_length=100, unique=True, blank=True)
    sp_code = models.CharField(max_length=50)
    sp_grp_code = models.CharField(max_length=50)
    coll_cent_code = models.CharField(max_length=50)

    # Description & Customer
    bill_desc = models.TextField(blank=True, null=True)
    cust_name = models.CharField(max_length=100)
    cust_phone = models.CharField(max_length=16, default="")
    cust_tin = models.CharField(max_length=20, default="")
    cust_id = models.CharField(max_length=25, default="19880202121040000228")
    cust_id_type = models.IntegerField(default=1)

    # Dates
    bill_gen_dt = models.DateTimeField()
    bill_expr_dt = models.DateTimeField(null=True, blank=True)

    # Approvals
    bill_gen_by = models.CharField(max_length=100, blank=True, null=True)
    bill_appr_by = models.CharField(max_length=100, blank=True, null=True)

    # Financials
    bill_amt = models.DecimalField(max_digits=20, decimal_places=2)
    bill_eqv_amt = models.DecimalField(max_digits=20, decimal_places=2)
    min_pay_amt = models.DecimalField(max_digits=20, decimal_places=2)

    bill_pay_opt = models.CharField(max_length=100)
    pay_plan = models.CharField(max_length=100)
    pay_lim_typ = models.CharField(max_length=100)
    pay_lim_amt = models.DecimalField(max_digits=20, decimal_places=2)

    coll_psp = models.CharField(max_length=50)
    time_to_live = models.PositiveIntegerField()
    ccy = models.CharField(max_length=4)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Bill #{self.bill_id} - {self.cust_name}"

    def save(self, *args, **kwargs):
        if not self.bill_id:
            today_str = datetime.today().strftime('%Y%m%d')
            prefix = "NEMC"
            count_today = Bill.objects.filter(bill_id__startswith=f"{prefix}-{today_str}").count()
            self.bill_id = f"{prefix}-{today_str}-{count_today + 1}"

        if self.bill_gen_dt:
            self.bill_expr_dt = self.bill_gen_dt + timedelta(days=self.time_to_live)
        super().save(*args, **kwargs)


class BillItem(models.Model):
    bill = models.ForeignKey('Bill', related_name='bill_items', on_delete=models.CASCADE)
    ref_bill_id = models.CharField(max_length=100)
    sub_sp_code = models.CharField(max_length=50)
    gfs_code = models.CharField(max_length=50)
    bill_item_ref = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    use_item_ref_on_pay = models.CharField(
        max_length=1,
        choices=[('Y', 'Yes'), ('N', 'No')],
        default='N'
    )
    bill_item_amount = models.DecimalField(max_digits=12, decimal_places=2)
    bill_item_eqv_amount = models.DecimalField(max_digits=12, decimal_places=2)
    collection_sp = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bill_item_ref} - {self.gfs_code}"
