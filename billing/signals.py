from django.http import JsonResponse

from billing.services import GePGService
import xml.etree.ElementTree as ET
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Bill

@receiver(post_save, sender=Bill)
def after_bill_item_saved(sender, instance, created, **kwargs):
    if created:
        service = GePGService()
        gepg_response = service.send_hardcoded_bill(instance)

        root = ET.fromstring(gepg_response)

        ack_status = root.findtext(".//AckStsCode")
        ack_desc = root.findtext(".//AckStsDesc")
        req_id = root.findtext(".//ReqId")

        response = {
            "success": True if ack_status == "7101" else False,
            "message": ack_desc,
            "ack_status": ack_status,
            "req_id": req_id,
            "raw_response": gepg_response
        }

        print(response)
