import json
from curl_cffi import requests
import uuid
import time
ses=requests.Session()
proxy = 'cloud_support:ZGV5OWY-DY49QSF-7KWB8HA-JQRXZU4-DARXZY6-OXFB5MY-UFYUKYE@private.residential.proxyrack.net:10004'
proxies = {'https':f'http://{proxy}'}
ses.proxies = proxies
nonce_val=str(uuid.uuid4())
timestamp =str (int(time.time()))

cookies = {
    # 'ASP.NET_SessionId': 'plrqniekaknfdlc0om1gcib1',
    # 'UserCountyCookie': 'AE',
    # 'UserCurrencyCookie': 'AED',
    # '__RequestVerificationToken': 'Fl2WlyCFZsjsgIKt8_94xlNI0UNCz6gomSwbJkZuI5K_MWxmdPiUhA92zsJ4RVnpMl8-UWc3SyfvmyU1ytU4TMI1_1Y1',
    # 'sxa_site': 'Air Arabia',
    'BOOKING_META_Language': 'en',
    # 'UserSelectedCountryCookie': 'AE',
    # 'UserSelectedCurrencyCookie': 'AED',
    # 'DL_HAS_UPCOMING_FLIGHT': 'false',
    # 'SC_ANALYTICS_GLOBAL_COOKIE': 'a1b5bb6aa4b74915b8407375c0b7ab7c|True',
    # 'BOOKING_INFO_PromoCode': '',
    # 'BOOKING_INFO_UserCurrency': 'AED',
    # 'BOOKING_META_TravelingForWork': '',
    # 'BOOKING_Value_AdultCount': '1',
    # 'BOOKING_Value_ChildrenCount': '0',
    # 'BOOKING_Value_InfantCount': '0',
    # 'air arabia#lang': 'en',
    # 'AA_FLOW': 'fb5a7d44eae5454e9c9bf6233769c60d',
    # 'carrierCode': 'G9',
    # 'BOOKING_INFO_Destination': 'VIE',
    # 'BOOKING_INFO_Origin': 'EVN',
    # 'BOOKING_INFO_Destination_Airport': 'VIE',
    # 'BOOKING_INFO_Origin_Airport': 'EVN',
    # 'BOOKING_DATE_DepartureDate': '12-03-2026',
    # 'BOOKING_DATE_ReturnDate': 'N',
    # 'CurrentSearchPath': '%2Ffare%2FAED%2FAE%2FEVN%2FVIE%2F12-03-2026%2FN%2F1%2F0%2F0%2FY%2FN%2FN',
    # 'BOOKING_INFO_JourneyType': 'one%20way',
    # 'BOOKING_INFO_Origin_AirportName': 'Yerevan',
    # 'BOOKING_INFO_Destination_AirportName': 'Vienna',
    # 'BOOKING_INFO_BaseCurrency': 'AED',
    # 'BOOKING_INFO_Hub': 'G9',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'api-key': '2a109656-f0c7-4362-a123-6c61e18af314',
    'content-type': 'application/json',
    'origin': 'https://www.airarabia.com',
    'priority': 'u=1, i',
    'referer': 'https://www.airarabia.com/en/booking/select-flight',
    'sec-ch-ua': '"Not:A-Brand";v="99", "Brave";v="145", "Chromium";v="145"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Linux"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'sec-gpc': '1',
    'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36',
    'x-requested-with': 'XMLHttpRequest',
    # 'cookie': 'ASP.NET_SessionId=plrqniekaknfdlc0om1gcib1; UserCountyCookie=AE; UserCurrencyCookie=AED; __RequestVerificationToken=Fl2WlyCFZsjsgIKt8_94xlNI0UNCz6gomSwbJkZuI5K_MWxmdPiUhA92zsJ4RVnpMl8-UWc3SyfvmyU1ytU4TMI1_1Y1; sxa_site=Air Arabia; BOOKING_META_Language=en; UserSelectedCountryCookie=AE; UserSelectedCurrencyCookie=AED; DL_HAS_UPCOMING_FLIGHT=false; SC_ANALYTICS_GLOBAL_COOKIE=a1b5bb6aa4b74915b8407375c0b7ab7c|True; BOOKING_INFO_PromoCode=; BOOKING_INFO_UserCurrency=AED; BOOKING_META_TravelingForWork=; BOOKING_Value_AdultCount=1; BOOKING_Value_ChildrenCount=0; BOOKING_Value_InfantCount=0; air arabia#lang=en; carrierCode=G9; BOOKING_INFO_BaseCurrency=AED; BOOKING_INFO_Hub=G9; AA_FLOW=36b5c6760ec4492aac6078482fa85153; BOOKING_INFO_Destination=EVN; BOOKING_INFO_Origin=VIE; BOOKING_INFO_Destination_Airport=EVN; BOOKING_INFO_Origin_Airport=VIE; BOOKING_INFO_JourneyType=return; BOOKING_DATE_DepartureDate=01-03-2026; BOOKING_DATE_ReturnDate=07-03-2026; CurrentSearchPath=%2Ffare%2FAED%2FAE%2FVIE%2FEVN%2F01-03-2026%2F07-03-2026%2F1%2F0%2F0%2FY%2FN%2FN; BOOKING_INFO_Origin_AirportName=Vienna; BOOKING_INFO_Destination_AirportName=Yerevan',
}

json_data = {
    'path': '/api/flight-results/Flightsearch',
    'nonce':nonce_val,
    'bodyHash':'3-gH0ZTyudUXnDSu8xt1JB8gtHIq0N29dBivoymOgkw',
}

response = ses.post('https://www.airarabia.com/api/security/token', cookies=cookies, headers=headers, json=json_data)
print(response.status_code)
open("load","w").write(response.text)
data = json.loads(response.text)

# Extract token
token = data.get("Token")
print("Extracted Token:", token)

cookies = {
    # 'ASP.NET_SessionId': 'plrqniekaknfdlc0om1gcib1',
    # 'UserCountyCookie': 'AE',
    # 'UserCurrencyCookie': 'AED',
    # '__RequestVerificationToken': 'Fl2WlyCFZsjsgIKt8_94xlNI0UNCz6gomSwbJkZuI5K_MWxmdPiUhA92zsJ4RVnpMl8-UWc3SyfvmyU1ytU4TMI1_1Y1',
    # 'sxa_site': 'Air Arabia',
    'BOOKING_META_Language': 'en',
    # 'UserSelectedCountryCookie': 'AE',
    # 'UserSelectedCurrencyCookie': 'AED',
    # 'DL_HAS_UPCOMING_FLIGHT': 'false',
    # 'SC_ANALYTICS_GLOBAL_COOKIE': 'a1b5bb6aa4b74915b8407375c0b7ab7c|True',
    # 'BOOKING_INFO_PromoCode': '',
    # 'BOOKING_INFO_UserCurrency': 'AED',
    # 'BOOKING_META_TravelingForWork': '',
    # 'BOOKING_Value_AdultCount': '1',
    # 'BOOKING_Value_ChildrenCount': '0',
    # 'BOOKING_Value_InfantCount': '0',
    # 'air arabia#lang': 'en',
    # 'AA_FLOW': 'fb5a7d44eae5454e9c9bf6233769c60d',
    # 'carrierCode': 'G9',
    # 'BOOKING_INFO_Destination': 'VIE',
    # 'BOOKING_INFO_Origin': 'EVN',
    # 'BOOKING_INFO_Destination_Airport': 'VIE',
    # 'BOOKING_INFO_Origin_Airport': 'EVN',
    # 'BOOKING_DATE_DepartureDate': '12-03-2026',
    # 'BOOKING_DATE_ReturnDate': 'N',
    # 'CurrentSearchPath': '%2Ffare%2FAED%2FAE%2FEVN%2FVIE%2F12-03-2026%2FN%2F1%2F0%2F0%2FY%2FN%2FN',
    # 'BOOKING_INFO_JourneyType': 'one%20way',
    # 'BOOKING_INFO_Origin_AirportName': 'Yerevan',
    # 'BOOKING_INFO_Destination_AirportName': 'Vienna',
    # 'BOOKING_INFO_BaseCurrency': 'AED',
    # 'BOOKING_INFO_Hub': 'G9',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'api-key': '2a109656-f0c7-4362-a123-6c61e18af314',
    'authorization': f'Bearer {token}',
    'content-type': 'application/json',
    'origin': 'https://www.airarabia.com',
    'priority': 'u=1, i',
    'referer': 'https://www.airarabia.com/en/booking/select-flight',
    'sec-ch-ua': '"Not:A-Brand";v="99", "Brave";v="145", "Chromium";v="145"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Linux"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'sec-gpc': '1',
    'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36',
    'x-nonce': nonce_val,
    'x-requested-with': 'XMLHttpRequest',
    'x-timestamp': timestamp
    # 'cookie': 'ASP.NET_SessionId=plrqniekaknfdlc0om1gcib1; UserCountyCookie=AE; UserCurrencyCookie=AED; __RequestVerificationToken=Fl2WlyCFZsjsgIKt8_94xlNI0UNCz6gomSwbJkZuI5K_MWxmdPiUhA92zsJ4RVnpMl8-UWc3SyfvmyU1ytU4TMI1_1Y1; sxa_site=Air Arabia; BOOKING_META_Language=en; UserSelectedCountryCookie=AE; UserSelectedCurrencyCookie=AED; DL_HAS_UPCOMING_FLIGHT=false; SC_ANALYTICS_GLOBAL_COOKIE=a1b5bb6aa4b74915b8407375c0b7ab7c|True; BOOKING_INFO_PromoCode=; BOOKING_INFO_UserCurrency=AED; BOOKING_META_TravelingForWork=; BOOKING_Value_AdultCount=1; BOOKING_Value_ChildrenCount=0; BOOKING_Value_InfantCount=0; air arabia#lang=en; AA_FLOW=fb5a7d44eae5454e9c9bf6233769c60d; carrierCode=G9; BOOKING_INFO_Destination=VIE; BOOKING_INFO_Origin=EVN; BOOKING_INFO_Destination_Airport=VIE; BOOKING_INFO_Origin_Airport=EVN; BOOKING_DATE_DepartureDate=12-03-2026; BOOKING_DATE_ReturnDate=N; CurrentSearchPath=%2Ffare%2FAED%2FAE%2FEVN%2FVIE%2F12-03-2026%2FN%2F1%2F0%2F0%2FY%2FN%2FN; BOOKING_INFO_JourneyType=one%20way; BOOKING_INFO_Origin_AirportName=Yerevan; BOOKING_INFO_Destination_AirportName=Vienna; BOOKING_INFO_BaseCurrency=AED; BOOKING_INFO_Hub=G9',
}

json_data = {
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

response = ses.post(
    'https://www.airarabia.com/api/flight-results/Flightsearch',
    cookies=cookies,
    headers=headers,
    json=json_data,
)

print("Tok_Response :" , response.status_code)
open("token_resp","w").write(response.text)

