from curl_cffi import requests


cookies = {
    'ASP.NET_SessionId': 'plrqniekaknfdlc0om1gcib1',
    'UserCountyCookie': 'AE',
    'UserCurrencyCookie': 'AED',
    '__RequestVerificationToken': 'Fl2WlyCFZsjsgIKt8_94xlNI0UNCz6gomSwbJkZuI5K_MWxmdPiUhA92zsJ4RVnpMl8-UWc3SyfvmyU1ytU4TMI1_1Y1',
    'sxa_site': 'Air Arabia',
    'BOOKING_META_Language': 'en',
    'UserSelectedCountryCookie': 'AE',
    'UserSelectedCurrencyCookie': 'AED',
    'DL_HAS_UPCOMING_FLIGHT': 'false',
    'SC_ANALYTICS_GLOBAL_COOKIE': 'a1b5bb6aa4b74915b8407375c0b7ab7c|True',
    'BOOKING_INFO_PromoCode': '',
    'BOOKING_INFO_UserCurrency': 'AED',
    'BOOKING_META_TravelingForWork': '',
    'BOOKING_Value_AdultCount': '1',
    'BOOKING_Value_ChildrenCount': '0',
    'BOOKING_Value_InfantCount': '0',
    'air arabia#lang': 'en',
    'AA_FLOW': 'fb5a7d44eae5454e9c9bf6233769c60d',
    'carrierCode': '3O',
    'BOOKING_INFO_Destination': 'CNR',
    'BOOKING_INFO_Origin': 'BRU',
    'BOOKING_INFO_Destination_Airport': 'RBA',
    'BOOKING_INFO_Origin_Airport': 'BRU',
    'BOOKING_DATE_DepartureDate': '20-03-2026',
    'BOOKING_DATE_ReturnDate': 'N',
    'CurrentSearchPath': '%2Ffare%2FAED%2FAE%2FBRU%2FCNR%2F20-03-2026%2FN%2F1%2F0%2F0%2FY%2FN%2FY',
    'BOOKING_INFO_JourneyType': 'one%20way',
    'BOOKING_INFO_Origin_AirportName': 'Brussels',
    'BOOKING_INFO_Destination_AirportName': 'Rabat',
    'BOOKING_INFO_BaseCurrency': 'MAD',
    'BOOKING_INFO_Hub': '3O',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'api-key': '2a109656-f0c7-4362-a123-6c61e18af314',
    'authorization': 'Bearer eyJzaWQiOiJXSTZCQjBYV2U5ZU9oN3ZKUURUdi1lQmd4UW9IOHhiTGVrZGxib3puYWhRIiwicGF0aCI6Ii9hcGkvZmxpZ2h0LXJlc3VsdHMvRmxpZ2h0c2VhcmNoIiwibm9uY2UiOiI4NGRmMDRmMy03YzMwLTQwMTYtYjE2YS0zNTRhMWMxZTlmNmUiLCJiaCI6Ii1sOEZ4WXJzaE9nTXA0b056Tm9qMzYycVRoclNTZG9mUlB1TVgyX0VPeDgiLCJleHAiOjE3NzIwMDkzMDd9.qRHOgV8-gCU7yzjapSWdP4a6lSixjI1bxeTmrErEnQE',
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
    'x-nonce': '84df04f3-7c30-4016-b16a-354a1c1e9f6e',
    'x-requested-with': 'XMLHttpRequest',
    'x-timestamp': '1772009247',
    # 'cookie': 'ASP.NET_SessionId=plrqniekaknfdlc0om1gcib1; UserCountyCookie=AE; UserCurrencyCookie=AED; __RequestVerificationToken=Fl2WlyCFZsjsgIKt8_94xlNI0UNCz6gomSwbJkZuI5K_MWxmdPiUhA92zsJ4RVnpMl8-UWc3SyfvmyU1ytU4TMI1_1Y1; sxa_site=Air Arabia; BOOKING_META_Language=en; UserSelectedCountryCookie=AE; UserSelectedCurrencyCookie=AED; DL_HAS_UPCOMING_FLIGHT=false; SC_ANALYTICS_GLOBAL_COOKIE=a1b5bb6aa4b74915b8407375c0b7ab7c|True; BOOKING_INFO_PromoCode=; BOOKING_INFO_UserCurrency=AED; BOOKING_META_TravelingForWork=; BOOKING_Value_AdultCount=1; BOOKING_Value_ChildrenCount=0; BOOKING_Value_InfantCount=0; air arabia#lang=en; AA_FLOW=fb5a7d44eae5454e9c9bf6233769c60d; carrierCode=3O; BOOKING_INFO_Destination=CNR; BOOKING_INFO_Origin=BRU; BOOKING_INFO_Destination_Airport=RBA; BOOKING_INFO_Origin_Airport=BRU; BOOKING_DATE_DepartureDate=20-03-2026; BOOKING_DATE_ReturnDate=N; CurrentSearchPath=%2Ffare%2FAED%2FAE%2FBRU%2FCNR%2F20-03-2026%2FN%2F1%2F0%2F0%2FY%2FN%2FY; BOOKING_INFO_JourneyType=one%20way; BOOKING_INFO_Origin_AirportName=Brussels; BOOKING_INFO_Destination_AirportName=Rabat; BOOKING_INFO_BaseCurrency=MAD; BOOKING_INFO_Hub=3O',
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
            'originCountryCode': 'AE',
            'currency': 'MAD',
            'promotion': {
                'type': 'PROMO_CODE',
            },
        },
        'journeyInfo': [
            {
                'origin': 'BRU',
                'destination': 'CNR',
                'destinationCity': True,
                'originCity': False,
                'departureDateTime': '2026-03-20T00:00:00',
                'departureVariance': 3,
            },
        ],
        'transactionId': None,
        'sessionId': None,
        'carrierCode': '3O',
    },
}

response = requests.post(
    'https://www.airarabia.com/api/flight-results/Flightsearch',
    cookies=cookies,
    headers=headers,
    json=json_data,
)

# Note: json_data will not be serialized by requests
# exactly as it was in the original request.
#data = '{"dataModel":{"travellerQuantity":{"adultCount":"1","childCount":"0","infantCount":"0"},"preferences":{"cabinClass":"Y","logicalCabinClass":"Y","originCountryCode":"AE","currency":"MAD","promotion":{"type":"PROMO_CODE"}},"journeyInfo":[{"origin":"BRU","destination":"CNR","destinationCity":true,"originCity":false,"departureDateTime":"2026-03-20T00:00:00","departureVariance":3}],"transactionId":null,"sessionId":null,"carrierCode":"3O"}}'
#response = requests.post('https://www.airarabia.com/api/flight-results/Flightsearch', cookies=cookies, headers=headers, data=data)
print(response.status_code)
open("tk_load","w").write(response.text)