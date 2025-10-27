import uuid
from datetime import datetime, timedelta, date
import requests
from django.conf import settings

from billing.models import BillHeaderConfig


# GePGService is responsible for preparing and sending a hardcoded bill request to the GePG API
class GePGService:
    def __init__(self):
        # Load necessary settings from Django configuration
        self.endpoint = settings.GEPG_ENDPOINT_URL
        self.gepg_code = settings.GEPG_CODE
        self.gepg_com = settings.GEPG_COM
        self.gepg_alg = settings.GEPG_ALG
        self.private_key_path = settings.GEPG_PRIVATE_KEY_PATH

    """
        Method to send a bill request with predefined values to the GePG endpoint
        Generate current datetime in ISO format for bill generation timestamp
        Hardcoded bill ID and expiry date (30 days from today)
        Prepare XML body with all required bill details
    """
    def send_hardcoded_bill(self, bill):
        get_bill_header = BillHeaderConfig.objects.get(is_active=True)
        req_id = get_bill_header.req_id
        sp_group_code = get_bill_header.sp_group_code
        system_code = get_bill_header.system_code
        bill_type = get_bill_header.bill_type
        pay_type = get_bill_header.pay_type.code
        group_bill_id =  uuid.uuid4()

        xml_body = f"""     
<billSubReq>
	<BillHdr>
		<ReqId>{req_id}</ReqId>
		<SpGrpCode>{sp_group_code}</SpGrpCode>
		<SysCode>{system_code}</SysCode>
		<BillTyp>{bill_type}</BillTyp>
		<PayTyp>{pay_type}</PayTyp>
		<GrpBillId>{group_bill_id}</GrpBillId>
	</BillHdr>
	<BillDtls>
		<BillDtl>
			<BillId>{bill.bill_id}</BillId>
			<SpCode>{bill.sp_code}</SpCode>
			<CollCentCode>{bill.coll_cent_code}</CollCentCode>
			<BillDesc>{bill.bill_desc}</BillDesc>
			<CustTin>{bill.cust_tin}</CustTin>
			<CustId>{bill.cust_id}</CustId>
			<CustIdTyp>{bill.cust_id_type}</CustIdTyp>
			<CustAccnt>0152237275300</CustAccnt>
			<CustName>{bill.payer}</CustName>
			<CustCellNum>{bill.cust_phone}</CustCellNum>
			<CustEmail>mnokotem@gmail.com</CustEmail>
			<BillGenDt>2025-06-20T09:54:17.286</BillGenDt>
			<BillExprDt>2025-07-21T09:03:55.948500</BillExprDt>
			<BillGenBy>System</BillGenBy>
			<BillApprBy>System</BillApprBy>
			<BillAmt>{bill.bill_amt}</BillAmt>
			<BillEqvAmt>{bill.bill_eqv_amt}</BillEqvAmt>
			<MinPayAmt>{bill.bill_amt}</MinPayAmt>
			<Ccy>{bill.ccy}</Ccy>
			<ExchRate>{bill.exchange_rate}</ExchRate>
			<BillPayOpt>1</BillPayOpt>
			<PayPlan>1</PayPlan>
			<PayLimTyp>1</PayLimTyp>
			<PayLimAmt>10000000.00</PayLimAmt>
			<CollPsp>PSP020</CollPsp>
			<BillItems>
				<BillItem>
					<RefBillId>NEMC-20250621-1</RefBillId>
					<SubSpCode>3001</SubSpCode>
					<GfsCode>1403541</GfsCode>
					<BillItemRef>NEMC-20250621-1</BillItemRef>
					<UseItemRefOnPay>N</UseItemRefOnPay>
					<BillItemAmt>10000.00</BillItemAmt>
					<BillItemEqvAmt>10000.00</BillItemEqvAmt>
					<CollSp>SP19944</CollSp>
				</BillItem>
			</BillItems>
		</BillDtl>
	</BillDtls>
</billSubReq>
""".strip()

        """ 
            Digitally sign the XML body
            Combine XML body and signature into final payload to be sent
            Prepare headers required by GePG API
            Send POST request to GePG endpoint with XML payload
            Raise exception if the request failed
            Return raw response text from GePG
        """
        signature = self.sign_xml(xml_body)

        final_payload = f"<Gepg>{xml_body}<signature>{signature}</signature></Gepg>"

        headers = {
            "Content-Type": "application/xml",
            "Gepg-Code": self.gepg_code,
            "Gepg-Com": self.gepg_com,
            "Gepg-Alg": self.gepg_alg,
        }

        # print(final_payload)
        # print(headers)

        response = requests.post(self.endpoint, data=final_payload, headers=headers)

        if not response.ok:
            raise Exception(f"Failed to send XML: {response.status_code} {response.text}")

        return response.text

    # Helper method to sign the XML using the private key
    def sign_xml(self, xml_str):
        from base64 import b64encode
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import padding
        from cryptography.hazmat.backends import default_backend

        try:
            # Load the private key from file (DER format expected)
            with open(self.private_key_path, "rb") as key_file:
                private_key = serialization.load_der_private_key(
                    key_file.read(), password=None, backend=default_backend()
                )
        except ValueError as e:
            # Raise  exception on key loading failure
            raise Exception("Invalid private key format or unsupported encryption.") from e

        # Sign the XML string using SHA256 and PKCS1v15 padding
        signature = private_key.sign(
            xml_str.encode("utf-8"),
            padding.PKCS1v15(),
            hashes.SHA256()
        )

        # Encode the signature in base64 and return as string
        return b64encode(signature).decode("utf-8")
