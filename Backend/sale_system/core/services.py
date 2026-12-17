from datetime import datetime
from bson import ObjectId
from .models import Transactions, Customer


def create_transaction(trans_amount,paid,price_kg=None,sale_kg=None,customer_name=None):
    try:
        if price_kg:
            sale_kg = trans_amount/price_kg
        elif sale_kg:
            price_kg = trans_amount/sale_kg

        customer = None
        credit_amount = trans_amount - paid
        total_credit_amount = credit_amount
        if customer_name:
            customer = Customer.objects(name=customer_name).first()
            if customer:
                total_credit_amount += customer.pending_amount
                customer.pending_amount = total_credit_amount
                print(total_credit_amount)
                customer.updated_at = datetime.now()
                customer.save()
            else:
                customer = Customer(
                    name=customer_name,
                    pending_amount=total_credit_amount,
                    updated_at=datetime.now(),
                )
                customer.save()

    #    profit_ratio = ((price_kg-cost_kg)/price_kg)
    #    profit=trans_amount*profit_ratio



        transaction = Transactions(
            customer = customer if customer else None,
            gas_price_kg = price_kg,
            transaction_amount = trans_amount,
            gas_sale_kg = sale_kg,
            amount_paid = paid,
            pending_amount = credit_amount,
      #      profit = profit,
            transaction_date_time = datetime.now()
        )
        transaction.save()
        return {
            "message":"Transaction created successfully",
            "id":str(transaction.id),
            "transaction_amount":transaction.transaction_amount,
            "sale_kg":transaction.gas_sale_kg,
            "pending_amount":transaction.pending_amount
        }
    except Exception as e:
        return {"error": str(e)}
