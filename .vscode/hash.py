import json
import hashlib
import base64
from collections import OrderedDict

# --- Input payload based on your data ---
kt ={
    'dataModel': {
        'travellerQuantity': {
            'adultCount': '1',
            'childCount': '0',
            'infantCount': '0',
        },
        'preferences': {
            'cabinClass': 'Y',
            'logicalCabinClass': 'Y',
            'originCountryCode': 'IN',
            'currency': 'AED',
            'promotion': {
                'type': 'PROMO_CODE',
            },
        },
        'journeyInfo': [
            {
                'origin': 'BAH',
                'destination': 'GYD',
                'destinationCity': False,
                'originCity': False,
                'departureDateTime': '2026-03-12T00:00:00',
                'departureVariance': 3,
            },
        ],
        'transactionId': None,
        'sessionId': None,
        'carrierCode': 'G9',
    },
}

kt_json = json.dumps(kt, separators=(',', ':'), ensure_ascii=False)

# JS-compatible SHA-256 Base64 URL-safe hash
def sha256_base64url_js(s):
    utf8_bytes = s.encode("utf-8")
    hash_bytes = hashlib.sha256(utf8_bytes).digest()
    js_string = "".join(chr(b) for b in hash_bytes)
    b64 = base64.b64encode(js_string.encode("latin1")).decode("ascii")
    return b64.replace("+", "-").replace("/", "_").rstrip("=")

# Compute the hash
body_hash = sha256_base64url_js(kt_json)
print(body_hash)