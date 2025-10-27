import datetime
import uuid
import xml.etree.ElementTree as ET

from django.http import HttpResponse
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from configuration.models import Fee, ExchangeRate, Vat, WithHolding
from user.models import User
from utils.custom_response import CustomPagination
from .models import Bill, BillHeaderConfig, BillItem
from .serilizers import BillSerializer
from .services import GePGService


@csrf_exempt
def gepg_callback(request):
    ack_response = """"""
    try:
        xml_data = request.body.decode("utf-8").strip()

        if not xml_data:
            print("Empty XML payload received from GePG")
            return HttpResponse("Invalid XML", status=400)

        print("📩 Received XML:\n", xml_data)
        ack_response = f"""{xml_data}"""
        root = ET.fromstring(xml_data)
        bill_id = root.findtext(".//BillId")
        control_number = root.findtext(".//BillCntrNum")
        status_code = root.findtext(".//BillStsCode")
        status_desc = root.findtext(".//BillStsDesc")

        print("Bill ID:", bill_id)
        print("Control Number:", control_number)
        print("Status Code:", status_code)
        print("Status Desc:", status_desc)

    except ET.ParseError as e:
        print("XML ParseError:", e)
        return HttpResponse("Invalid XML format", status=400)

    ack_response = ack_response.strip()

    return HttpResponse(ack_response, content_type="application/xml")


@csrf_exempt
def send_test_gepg_bill(request):
    try:
        # Send request to GePG
        service = GePGService()
        gepg_response = service.send_hardcoded_bill()

        # Parse the response XML
        root = ET.fromstring(gepg_response)

        ack_status = root.findtext(".//AckStsCode")
        ack_desc = root.findtext(".//AckStsDesc")
        req_id = root.findtext(".//ReqId")

        return JsonResponse({
            "success": True if ack_status == "7101" else False,
            "message": ack_desc,
            "ack_status": ack_status,
            "req_id": req_id,
            "raw_response": gepg_response
        })

    except ET.ParseError:
        return JsonResponse({
            "success": False,
            "message": "Failed to parse GePG response",
            "error": "Invalid XML format"
        }, status=500)

    except Exception as e:
        return JsonResponse({
            "success": False,
            "message": "Failed to send bill to GePG",
            "errors": str(e)
        }, status=500)


class TestRequestBill(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        data = request.data
        authenticated_user = request.user

        get_payer = User.objects.get(id=int(data['payer']))
        get_exchange_rate = ExchangeRate.objects.get(id=int(data['exchangeRate']))
        print("wat:", data['vat'])
        get_vat = Vat.objects.get(id=data['vat'])
        get_withholding = WithHolding.objects.get(id=int(data['withholding']))

        total_amount = 0
        for bill_item in data.get('billItems', []):
            fee = Fee.objects.get(id=bill_item['fee'])
            quantity = bill_item.get('quantity')
            if quantity < 1:
                quantity = 1
            amount = fee.amount * bill_item['quantity']
            total_amount += amount

        get_bill_header = BillHeaderConfig.objects.get(is_active=True)
        bill = Bill(
            # Logged values (not relations) done
            collection_center=authenticated_user.office.name,
            currency=f"{get_exchange_rate.currency.code}",
            exchange_rate=f"{get_exchange_rate.rate}",
            vat=f"{get_vat.rate}",
            withholding=f"{get_withholding.rate}",

            # status done
            renewable=data["renewable"] or False,
            renewed=False,
            type=0,
            status=0,

            # payer done
            payer=f"{get_payer.first_name} {get_payer.last_name}",
            req_id=uuid.uuid4(),
            sp_grp_code=get_bill_header.sp_group_code,
            sys_code=get_bill_header.system_code,
            bill_typ=get_bill_header.bill_type,
            pay_typ=get_bill_header.pay_type.code,

            grp_bill_id=uuid.uuid1(),
            sp_code=get_bill_header.sp_group_code,
            coll_cent_code=authenticated_user.office.abb,

            bill_desc=data["billDescription"],
            cust_name=f"{get_payer.first_name} {get_payer.last_name}",

            bill_gen_by=f"{authenticated_user.first_name}",
            bill_appr_by="",
            bill_gen_dt=timezone.now(),
            bill_amt=total_amount,
            bill_eqv_amt=total_amount,
            min_pay_amt=total_amount,

            bill_pay_opt=1,
            pay_plan=1,
            pay_lim_typ=1,
            pay_lim_amt=0.0,

            coll_psp="PSP020",
            time_to_live=data["controlNumberValidity"],
            ccy=f"{get_exchange_rate.currency.code}"
        )

        bill.save()
        for bill_item in data.get('billItems', []):
            try:
                fee = Fee.objects.get(id=bill_item['fee'])
                quantity = bill_item.get('quantity')
                if quantity < 1:
                    quantity = 1
                amount = fee.amount * bill_item['quantity']
                BillItem.objects.create(
                    bill=bill,
                    ref_bill_id=bill.bill_id,
                    sub_sp_code="3001",
                    quantity=quantity,
                    gfs_code=fee.gfs.code,
                    bill_item_ref=bill.bill_id,
                    use_item_ref_on_pay="N",
                    bill_item_amount=amount,
                    bill_item_eqv_amount=amount,
                    collection_sp=get_bill_header.sp_group_code,
                )

                total_amount += amount
            except Fee.DoesNotExist:
                return Response({"error": f"Fee with id {bill_item['fee']} not found."},
                                status=status.HTTP_404_NOT_FOUND)



        return Response({"message": "Bill processed successfully."}, status=status.HTTP_201_CREATED)

@extend_schema_view(
    list=extend_schema(tags=["Bills APIs"]),
    retrieve=extend_schema(tags=["Bills APIs"]),
    create=extend_schema(tags=["Bills APIs"]),
    update=extend_schema(tags=["Bills APIs"]),
    partial_update=extend_schema(tags=["Bills APIs"]),
    destroy=extend_schema(tags=["Bills APIs"]),
)
class BillViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Bill.objects.all().order_by('-created_at')
    serializer_class = BillSerializer
    pagination_class = CustomPagination