from datetime import datetime

from mongoengine import Document, StringField, IntField, FloatField, DateTimeField, ReferenceField

# Create your models here.

class Customer(Document):
    name = StringField(required=True)
   # last_payment = IntField(required=True)
    pending_amount = IntField(required=False)
    updated_at = DateTimeField(default=datetime.now)

class Transactions(Document):
    customer = ReferenceField(Customer)
    gas_price_kg = IntField(required=True)
    transaction_amount = IntField(required=True)
    gas_sale_kg = FloatField(required=True)
    amount_paid = IntField(required=True)
    pending_amount = IntField()
  #  profit = FloatField(required=True)
    transaction_date_time = DateTimeField(default=datetime.now)
    updated_at = DateTimeField(default=datetime.now)
