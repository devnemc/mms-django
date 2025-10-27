import uuid

from django.db import models


class WithHolding(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    createdBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='with_hold_created_by')
    updatedBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='with_hold_updated_by')

    def __str__(self):
        return f"{self.name}-{self.code}"

    class Meta:
        ordering = ['createdAt']
        db_table = 'with_holding'
        unique_together = (('name', 'code'),)


class Vat(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=50)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    createdBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='vats_createdBy')
    updatedBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='vats_updatedBy')

    def __str__(self):
        return f"{self.name}-{self.code}"

    class Meta:
        ordering = ['createdAt']
        db_table = 'vat'
        unique_together = (('name', 'code'),)


class SpCode(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    spCode = models.CharField(max_length=10, unique=True)
    createBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='sp_code_createdBy')
    updateBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='sp_code_updatedBy')
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)


class SubSpCode(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    subSpCode = models.CharField(max_length=100, unique=True)
    spCode = models.ForeignKey(SpCode, on_delete=models.CASCADE, related_name='subsp_code_spCode')
    createBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='subsp_code_createdBy')
    updateBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='subsp_code_updatedBy')
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.subSpCode}"

    class Meta:
        ordering = ['createdAt']
        db_table = 'subsp_code'
        unique_together = (('subSpCode', 'spCode'),)


class Gfs(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    code = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    description = models.TextField()
    createBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='gfs_createdBy')
    updateBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='gfs_updatedBy')
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name}-{self.code}"

    class Meta:
        db_table = 'gfs'
        unique_together = (('code', 'name'),)
        ordering = ['createdAt']


class Currency(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    code = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    description = models.TextField()
    createBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='currency_createdBy')
    updateBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='currency_updatedBy')
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name}-{self.code}"

    class Meta:
        db_table = 'currency'
        unique_together = (('code', 'name'),)
        ordering = ['createdAt']


class ExchangeRate(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    used = models.BooleanField()
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    status = models.IntegerField()
    effectiveDate = models.DateField()
    currency = models.ForeignKey(Currency, on_delete=models.CASCADE, related_name='exchange_currency')
    createBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='exchange_createdBy')
    updateBy = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='exchange_updatedBy')
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"currency: {self.currency.name}-{self.rate}"

    class Meta:
        db_table = 'exchange_rate'
        ordering = ['createdAt']


class CollectionCenter(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    name = models.CharField(max_length=200)
    abb = models.CharField(max_length=20)
    original_description = models.TextField()
    status = models.BooleanField(default=True)
    for_facility = models.BooleanField(default=True)
    description = models.TextField()
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'collection_center'
        unique_together = ('name', 'abb')


class FeeCategory(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    name = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'fee_category'


class Fee(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    category = models.ForeignKey(FeeCategory, on_delete=models.CASCADE)
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    gfs = models.ForeignKey(Gfs, on_delete=models.CASCADE, related_name='fee_gfs')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    active = models.BooleanField(default=True)
    minimum = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    maximum = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    ttl = models.PositiveIntegerField("TTL (in days)", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    create_by = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='fee_createdBy')
    updated_at = models.DateTimeField(auto_now=True)
    updated_by = models.ForeignKey('user.User', on_delete=models.CASCADE, related_name='fee_updatedBy')

    def __str__(self):
        return f"{self.code} - {self.name}"
