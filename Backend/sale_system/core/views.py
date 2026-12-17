from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import datetime, time, date

from .models import Transactions, Customer
from .services import create_transaction
# Create your views here.
@api_view(['POST'])
def create_transaction_api(request):
    try:
        price_kg = request.data.get('price_kg')
        trans_amount = request.data.get('trans_amount')
        sale_kg = request.data.get('sale_kg')
        paid = request.data.get('paid')
       # cost_kg = request.data.get('cost_kg')
        customer = request.data.get('customer')

        def to_num(x):
            return float(x) if x not in [None, ""] else None

        price_kg = to_num(price_kg)
        trans_amount = to_num(trans_amount)
        sale_kg = to_num(sale_kg)
        paid = to_num(paid)



        if not trans_amount:
            return Response({'error': 'Missing required fields'}, status=status.HTTP_400_BAD_REQUEST)

        if paid - trans_amount < 0 and not customer:
            return Response({'error': 'Customer field required'}, status=status.HTTP_400_BAD_REQUEST)

        result = create_transaction(trans_amount,paid,price_kg, sale_kg,customer)
        if "error" in result:
            return Response(result,status=status.HTTP_400_BAD_REQUEST)

        return Response(result,status=status.HTTP_200_OK)

    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)




@api_view(['GET'])
def get_sale_by_date(request):
    try:
        start_date = request.GET.get('start_date')
        end_date = request.GET.get('end_date')

        start_date = datetime.strptime(start_date, '%Y-%m-%d')
        end_date = datetime.strptime(end_date, '%Y-%m-%d')

        start = datetime.combine(start_date, time.min)
        end = datetime.combine(end_date, time.max)

        transactions = Transactions.objects(transaction_date_time__gte=start,
                                            transaction_date_time__lt=end)

        total_sale = transactions.sum('transaction_amount')
        total_kg = transactions.sum('gas_sale_kg')
        total_paid = transactions.sum('amount_paid')
        total_pending_amount = transactions.sum('pending_amount')
        data = {
            'total_sale': total_sale or 0,
            'total_sale_kg': total_kg or 0,
            'total_pay': total_paid or 0,
            'total_pending_amount': total_pending_amount or 0,
        }


        return Response(data,status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_daily_sale(request):
    try:
        today_start = datetime.combine(date.today(), time.min)
        today_end = datetime.combine(date.today(), time.max)
        transactions = Transactions.objects(transaction_date_time__gte = today_start,
                                            transaction_date_time__lt = today_end)


        total_sale = transactions.sum('transaction_amount')
        total_kg = transactions.sum('gas_sale_kg')
        total_paid = transactions.sum('amount_paid')
        total_pending_amount = transactions.sum('pending_amount')

        data = {
            'total_sale_today': total_sale or 0,
            'total_sale_kg_today': total_kg or 0,
            'total_pay_today': total_paid or 0,
            'total_pending_amount_today': total_pending_amount or 0,
        }
        return Response(data,status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


