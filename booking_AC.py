import requests
import re
from datetime import datetime
import json
import urllib.parse
import random
import time


class Booking():
    def __init__(self):
        self.delay = random.randint(7,12)
    
    def load_dynamic(self,se,adults):
        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-US,en;q=0.9',
            'cache-control': 'no-cache',
            'ect': '3g',
            'pragma': 'no-cache',
            'priority': 'u=0, i',
            'referer': 'https://www.booking.com/',
            'sec-ch-ua': '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Linux"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-site',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
            # 'cookie': 'pcm_consent=analytical%3Dtrue%26countryCode%3DUS%26consentId%3D19883db3-ee06-4d6d-a597-e4abf33dca0a%26consentedAt%3D2025-11-25T03%3A45%3A03.971Z%26expiresAt%3D2026-05-24T03%3A45%3A03.971Z%26implicit%3Dtrue%26marketing%3Dtrue%26regionCode%3DMI%26regulation%3Dnone%26legacyRegulation%3Dnone; cors_js=1; BJS=-; bkng_sso_ses=e30; bkng_sso_session=e30; _gid=GA1.2.331585285.1764042327; _gcl_au=1.1.269741403.1764042329; FPID=FPID2.2.yVvI%2B0ag5ZpZAVXgzMgyThK8eg8hN9rj%2FAfXlHwsPfc%3D.1764042327; FPAU=1.1.269741403.1764042329; FPLC=VYbzawrhJ8M%2B7FgKHErztm9PZ60kR0jcNyXTAn9mp%2FmgBl4QmmH47wBBWz%2BMJodMnQoZr6Oq%2FI5PNOjpvJsvchPAqa5tjpj4QazTWrxw5WnPV0cN2stgGLtOyZVnHA%3D%3D; _yjsu_yjad=1764042331.c0afb172-5742-4384-a456-f0f5d7a0958a; pxcts=546c9658-c9b1-11f0-a34e-69c7942b3ee6; _pxvid=546c8b31-c9b1-11f0-a34d-8e57f743d3e4; ftr_blst_1h=1764042392703; __pxvid=5556a1c0-c9b1-11f0-a02c-964a5c6cd61f; AMP_TOKEN=%24NOT_FOUND; __gads=ID=283ff6de51d801b7:T=1764042754:RT=1764042754:S=ALNI_MbJVBAl_dJsmP8cp1QtaB_OGtRVOA; __gpi=UID=000012caffaf4714:T=1764042754:RT=1764042754:S=ALNI_MbKQRlX5FVNpZNcNA-X32FzDRez3A; __eoi=ID=3a8af5f990cddab4:T=1764042754:RT=1764042754:S=AA-AfjY84sSnkMwwdq6tid72GnIg; _ga_DC72C50JN6=GS2.1.s1764042394$o1$g1$t1764043201$j59$l0$h0; _uetsid=30d98630c9b111f0b3c14b88bf810691; _uetvid=30d9c1c0c9b111f0a7a64d9ca9f255f2; aws-waf-token=e30fa59d-942b-42e5-9687-665a9ad1196c:EgoAkAMdaCD9AQAA:7AksrdMVRksGrIIF8kH/wOVo1EMmgSNeR3NZo/dtGnmc42VRZS/mzpH84A6H4kEwiKmbt0CJHmvrTCLefr7vaDFSefVcKAXOHitAvzgCcm/SCtnsn1Ui8XBYkrm5yu5ZFhbMTCRnB57gzOaPeJthLyFvd2e8HmTX4D+PQqk73Lrf3kG6nv8UGQXQe/u1d9d0Nrg5qUU/JCVKaR7/xnDln/O7PruGIn+uglpFYC4ZzCTiKNX1; _ga_A12345=GS2.1.s1764042329$o1$g1$t1764044403$j32$l0$h2128091476; _px3=4e867723c5de9fea39738d6d26e89854a42f7da67a0e652cfd86860a2b6a5086:tJ7SAfdnF2J5cq6bTsLM0LlSVArywSwSGJ615y7YEJsWh4Jdgx3azzsH7J0U/dGTqLSU1/sbzM1z+6mwm3ymrQ==:1000:p8v+bP7GRuKDDM6dqi66Y77uvX9dihssudGoBDA2bSEaAmHvOUyNwskUF3iqBaH1A5qZVryy3hqox+OutynjFW2sTIEERGF7nMl/0yhWY3gq6NRyJmTZkwte2OgIuypIE7ZGColdknGWOnAaiAMA17qZ+2bOcFwBQgdGIM+nfwJnBVUl58o16gSz8zPrxPLY1fgHLRhksbQCIbiN9tmClJCDuw3dxHdpZCW+KtLxKNN+Fz8nGlsruKOXuf5WrBqBlqYG25NgO0KpOxA443mj6iDZZWl3tadrOrS1B0JhEIKlHugwB332YzXf/k6IAgD4fyUMNaQxleqpyblKYcDBp0k4LHXpYPrcDHTba3YyXN5BighqmyO+8Eprmer62dqvrDXTlTZGV9ue1lO7FlU0KxNLh0PPBa1aGEs3Zjtcv08=; _px2=eyJ1IjoiMDc3MjA4NzAtYzliNi0xMWYwLWI3NmEtZmY5MDEyMTRjYTZkIiwidiI6IjU0NmM4YjMxLWM5YjEtMTFmMC1hMzRkLThlNTdmNzQzZDNlNCIsInQiOjE3NjQwNDQ3MTEwNTgsImgiOiI1YTNkMWEyMTM3MjJmZWQxM2Q3NmJmYWNlZTA5MTExZDVkMzRjZWE3Nzc5MWRiNjkyZTkxNDAwZjMxZDNiZWFmIn0=; _ga=GA1.2.1445946996.1764042327; _dc_gtm_UA-2975581-1=1; forterToken=efdf15f8914c4ddf983ec5d5cb64667a_1764044408473__UDF43-mnf-a4_17ck; _pxde=64ba72307efec3670835fecf34e74c75da5d470d16ff2f0593f9ac0b9332651e:eyJ0aW1lc3RhbXAiOjE3NjQwNDQ0Mjc3NjMsImZfa2IiOjB9; bkng=11UmFuZG9tSVYkc2RlIyh9Yaa29%2F3xUOLbwcLxQQ4VaCqf2%2Bhk%2F9fRcHEsN%2B7WVOMQychreBlMvqLzCL4uNP2OIsX%2FmdTC4mz0w0sEB0rfK8v8WuEK0vdJRoFb970W2yuRcFVCiatgyufiW84eU716pfMTbGOQiQu09xrX4h%2BlQqtmoFxd2t3Cwm%2Ba0bgfdkRi0DDxeoxEjBg%3D; bkng_sso_auth=CAIQm8CWywYaZhfP1v0FLXO7Hcn73jSmweuhPWATQEL8zyjARNinr43DMsO/QosB+rrvJf5NXrOjz3PrZN7NTfBxj6ToqShI+J/7xccUy5bk20YQ0pWT4k39JdH+x9RoywkHTKaewn7mGOaBw1uRRg==',
        }

        params = {
            'aid': '304142',
            'url': f'https://packages.booking.com/wl/r/package/listings?origin={new_origin}&originType={new_originType}&destination={new_des}&destinationType={des_type}&departureDate={new_departureDate}&returnDate={new_returnDate}&numRooms=1&numAdults={adults}&childrenAges=&packageTypeCode=AC&wl_entry_point=bcom_lp',
            'lang': 'en',
            'token': 'UmFuZG9tSVYkc2RlIyh9YW1pqSiSI8VvAMJioFRuhcxQmACu2LGixcP2fKauT2MEwSoPF02DT-RUe7hWQkwVR59Zlt91YN54rXr17gt7zsHO8sCjja9HWLsMtwcAyHetLHt7_T9LqpNO2SerBKiKzsAUbqyz-N3fqE03XSY6_hlttK73PHWxeMxvjJsRCD0OJaXMUqfg77I4DdMjxD9spYc0aFA_dWWEmJyW4HNklnVgl4vLb-6KHRHlfQS_z5ccXQHeqC_juZzQVY-o4bTwPrGN4MD37EHV2Y7cUbSZsItS_AbMHWKHrMOY_l3h31eQMo6PQXPpYAc49Ay-JlUqZMSAmGGZ5AgwiPo5LpOzHE1asaHRLKbvnfjFo-mJuFAQrxTmUow_bdA',
        }

        print("fetching the details that are changing dynamically")
        response = se.get('https://booking.com/pxgo', params=params,headers=headers)
        print(response.status_code)

        with open("file_0","w",encoding="utf-8") as f:
            f.write(response.text)
        return response.text,se
    
    def load_outboundfl(self,se,adults):
        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-US,en;q=0.9',
            'cache-control': 'no-cache',
            'pragma': 'no-cache',
            'priority': 'u=0, i',
            'referer': 'https://www.booking.com/',
            'sec-ch-ua': '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Linux"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-site',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
            # 'cookie': 'pcm_consent=analytical%3Dtrue%26countryCode%3DUS%26consentId%3D19883db3-ee06-4d6d-a597-e4abf33dca0a%26consentedAt%3D2025-11-25T03%3A45%3A03.971Z%26expiresAt%3D2026-05-24T03%3A45%3A03.971Z%26implicit%3Dtrue%26marketing%3Dtrue%26regionCode%3DMI%26regulation%3Dnone%26legacyRegulation%3Dnone; cors_js=1; BJS=-; bkng_sso_ses=e30; bkng_sso_session=e30; _gid=GA1.2.331585285.1764042327; _gcl_au=1.1.269741403.1764042329; FPID=FPID2.2.yVvI%2B0ag5ZpZAVXgzMgyThK8eg8hN9rj%2FAfXlHwsPfc%3D.1764042327; FPAU=1.1.269741403.1764042329; FPLC=VYbzawrhJ8M%2B7FgKHErztm9PZ60kR0jcNyXTAn9mp%2FmgBl4QmmH47wBBWz%2BMJodMnQoZr6Oq%2FI5PNOjpvJsvchPAqa5tjpj4QazTWrxw5WnPV0cN2stgGLtOyZVnHA%3D%3D; _yjsu_yjad=1764042331.c0afb172-5742-4384-a456-f0f5d7a0958a; vid=v2025112422462146469107; SITESERVER=ID=LY04mnw0hwieGOv09EeaemhpJJzrfT35; pxcts=546c9658-c9b1-11f0-a34e-69c7942b3ee6; _pxvid=546c8b31-c9b1-11f0-a34d-8e57f743d3e4; ftr_blst_1h=1764042392703; __pxvid=5556a1c0-c9b1-11f0-a02c-964a5c6cd61f; AMP_TOKEN=%24NOT_FOUND; __gads=ID=283ff6de51d801b7:T=1764042754:RT=1764042754:S=ALNI_MbJVBAl_dJsmP8cp1QtaB_OGtRVOA; __gpi=UID=000012caffaf4714:T=1764042754:RT=1764042754:S=ALNI_MbKQRlX5FVNpZNcNA-X32FzDRez3A; __eoi=ID=3a8af5f990cddab4:T=1764042754:RT=1764042754:S=AA-AfjY84sSnkMwwdq6tid72GnIg; PL_CINFO=LY04mnw0hwieGOv09EeaemhpJJzrfT35~1764043198~v2; _ga_DC72C50JN6=GS2.1.s1764042394$o1$g1$t1764043201$j59$l0$h0; __cf_bm=Aw.tDmQUX_p2K5MBIkAhu4RAjMac8OuJkF_8EK1A7nY-1764044252-1.0.1.1-oqBHA.xDLxRcA44I4kCYCmAST7PZFsT3gq5l7vEP.a84mUO7fsvZo5IPa0xtrtmXbhDi.2H7py9BxgTSecEEx6iXY1jbvUtjrr2zMAt3gOI; _uetsid=30d98630c9b111f0b3c14b88bf810691; _uetvid=30d9c1c0c9b111f0a7a64d9ca9f255f2; aws-waf-token=e30fa59d-942b-42e5-9687-665a9ad1196c:EgoAkAMdaCD9AQAA:7AksrdMVRksGrIIF8kH/wOVo1EMmgSNeR3NZo/dtGnmc42VRZS/mzpH84A6H4kEwiKmbt0CJHmvrTCLefr7vaDFSefVcKAXOHitAvzgCcm/SCtnsn1Ui8XBYkrm5yu5ZFhbMTCRnB57gzOaPeJthLyFvd2e8HmTX4D+PQqk73Lrf3kG6nv8UGQXQe/u1d9d0Nrg5qUU/JCVKaR7/xnDln/O7PruGIn+uglpFYC4ZzCTiKNX1; _ga_A12345=GS2.1.s1764042329$o1$g1$t1764044403$j32$l0$h2128091476; OptanonAlertBoxClosed=2025-11-25T04:20:09.798Z; OptanonConsent=isGpcEnabled=0&datestamp=Tue+Nov+25+2025+09%3A50%3A10+GMT%2B0530+(India+Standard+Time)&version=202508.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=NotLandingPage&groups=C0001%3A1&AwaitingReconsent=false&geolocation=US%3BMI; _px3=4e867723c5de9fea39738d6d26e89854a42f7da67a0e652cfd86860a2b6a5086:tJ7SAfdnF2J5cq6bTsLM0LlSVArywSwSGJ615y7YEJsWh4Jdgx3azzsH7J0U/dGTqLSU1/sbzM1z+6mwm3ymrQ==:1000:p8v+bP7GRuKDDM6dqi66Y77uvX9dihssudGoBDA2bSEaAmHvOUyNwskUF3iqBaH1A5qZVryy3hqox+OutynjFW2sTIEERGF7nMl/0yhWY3gq6NRyJmTZkwte2OgIuypIE7ZGColdknGWOnAaiAMA17qZ+2bOcFwBQgdGIM+nfwJnBVUl58o16gSz8zPrxPLY1fgHLRhksbQCIbiN9tmClJCDuw3dxHdpZCW+KtLxKNN+Fz8nGlsruKOXuf5WrBqBlqYG25NgO0KpOxA443mj6iDZZWl3tadrOrS1B0JhEIKlHugwB332YzXf/k6IAgD4fyUMNaQxleqpyblKYcDBp0k4LHXpYPrcDHTba3YyXN5BighqmyO+8Eprmer62dqvrDXTlTZGV9ue1lO7FlU0KxNLh0PPBa1aGEs3Zjtcv08=; _px2=eyJ1IjoiMDc3MjA4NzAtYzliNi0xMWYwLWI3NmEtZmY5MDEyMTRjYTZkIiwidiI6IjU0NmM4YjMxLWM5YjEtMTFmMC1hMzRkLThlNTdmNzQzZDNlNCIsInQiOjE3NjQwNDQ3MTEwNTgsImgiOiI1YTNkMWEyMTM3MjJmZWQxM2Q3NmJmYWNlZTA5MTExZDVkMzRjZWE3Nzc5MWRiNjkyZTkxNDAwZjMxZDNiZWFmIn0=; _ga=GA1.2.1445946996.1764042327; _dc_gtm_UA-2975581-1=1; forterToken=efdf15f8914c4ddf983ec5d5cb64667a_1764044408473__UDF43-mnf-a4_17ck; _pxde=64ba72307efec3670835fecf34e74c75da5d470d16ff2f0593f9ac0b9332651e:eyJ0aW1lc3RhbXAiOjE3NjQwNDQ0Mjc3NjMsImZfa2IiOjB9; bkng_sso_auth=CAIQm8CWywYaZhfP1v0FLXO7Hcn73jSmweuhPWATQEL8zyjARNinr43DMsO/QosB+rrvJf5NXrOjz3PrZN7NTfBxj6ToqShI+J/7xccUy5bk20YQ0pWT4k39JdH+x9RoywkHTKaewn7mGOaBw1uRRg==; bkng=11UmFuZG9tSVYkc2RlIyh9Yaa29%2F3xUOLbVA9iGwA%2BUSzZo7BHcZJG3zoWT03d2kK%2FutmyY9MjovcdWLbgj2RNKERiZyz8bC48YW6SvtdM32aOxPSabrb1KtuZA127fIgGz93VZLOtrw3tVy6FO3TOyrkGS2UDKcLUP%2BVtrr2HemNMSzVhJqk5vsO4Zj4pbNEIL%2BF68PaLSBw%3D; wl_tracking=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ3bF9lbnRyeV9wb2ludCI6ImJjb21fbHAiLCJ3bF90b2tlbiI6Iloxc2tWU21OY3BSd3J6alZFZUVZT18wbkRPNDc1SERqQUlTVGxDY3J2dlF4TnpZME1EUTBORE0wIiwiaWF0IjoxNzY0MDQ0NDM1fQ.cqceiADDx9sypnihHezy2MDKLbjHdjpufit1hpio3mw; Referral=CLICKID=https%3A%2F%2Fwww.booking.com%2F&WEBENTRYTIME=11%2F24%2F2025%2023%3A20%3A36&ID=WWW.BOOKING.COM&PRODUCTID=&SOURCEID=RT',
        }

        params = {
            'cabin-class': f'{new_cabin}',
            'no-date-search': 'false',
            'usp-cache-key': f'{new_cache}',
            'cart-key': f'{new_cart}',
            'num-adults': adults,
            'search-type':f'{new_type}',
            'pkg-rguid': f'{new_pkg}',
        }
        time.sleep(self.delay)
        print("Fetch outbound flights")
        response = se.get(
            f'https://packages.booking.com/m/fly/search/{new_origin}-{new_des}-{new_departureDate}/{new_des}-{new_origin}-{new_returnDate}/',
            params=params,
            headers=headers,
        )
        print(response.status_code)
        with open("file_1","w",encoding="utf-8") as f:
            f.write(response.text)
        match = re.search(r'<script>window.__PRELOADED_STATE__\s*=\s*(\{.*?\})\s*</script>',response.text).group(1)
        return match,se
    


    def load_inboundfl(self,se,new_cguid,request_id,session_key,dept_code,arrival_code,start_date,end_date,f_index,fly_component,slice_keys,name,prices,stop,adults):
        headers = {
            'accept': 'application/json, text/plain, */*',
            'accept-language': 'en-US,en;q=0.9',
            'apollographql-client-name': 'm-fly-search',
            'apollographql-client-version': 'master-1.0.1313',
            'cache-control': 'no-cache',
            'cguid': f'{new_cguid}',
            'content-type': 'application/json',
            # 'newrelic': 'eyJ2IjpbMCwxXSwiZCI6eyJ0eSI6IkJyb3dzZXIiLCJhYyI6IjI0MDYzNTUiLCJhcCI6IjI0MDUzNTY4OSIsImlkIjoiMTdjNmU2ODU4YjhiNGZiZSIsInRyIjoiZTU2Y2FlMDgxZmYzNGY1YTRmYWJhMjhlMTVkZGJhY2IiLCJ0aSI6MTc2NDA0NDkwNzYwN319',
            'origin': 'https://packages.booking.com',
            'pragma': 'no-cache',
            'priority': 'u=1, i',
            'referer': f'https://packages.booking.com/m/fly/search/{new_origin}-{new_des}-{new_departureDate}/{new_des}-{new_origin}-{new_returnDate}/?cabin-class={new_cabin}&no-date-search=false&usp-cache-key={new_cache}&cart-key={new_cart}&num-adults={adults}&search-type={new_type}&pkg-rguid={new_pkg}',
            'sec-ch-ua': '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Linux"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            # 'traceparent': '00-e56cae081ff34f5a4faba28e15ddbacb-17c6e6858b8b4fbe-01',
            # 'tracestate': '2406355@nr=0-1-2406355-240535689-17c6e6858b8b4fbe----1764044907607',
            'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
            'workflow-id': 'WORKFLOW_ID_92ea05c2-570e-4957-99b5-65d7e31107dc',
            # 'x-newrelic-id': 'VgIHV1VWDRACV1hbAQIPUVw=',
            # 'x-pcln-cguid': 'LY04mnw0hwieGOv09EeaemhpJJzrfT35',
            # 'x-pcln-search-source': 'appname:mflysearch-pagename:listing-searchtype:ugs',
            # 'cookie': 'pcm_consent=analytical%3Dtrue%26countryCode%3DUS%26consentId%3D19883db3-ee06-4d6d-a597-e4abf33dca0a%26consentedAt%3D2025-11-25T03%3A45%3A03.971Z%26expiresAt%3D2026-05-24T03%3A45%3A03.971Z%26implicit%3Dtrue%26marketing%3Dtrue%26regionCode%3DMI%26regulation%3Dnone%26legacyRegulation%3Dnone; cors_js=1; BJS=-; bkng_sso_ses=e30; bkng_sso_session=e30; _gid=GA1.2.331585285.1764042327; _gcl_au=1.1.269741403.1764042329; FPID=FPID2.2.yVvI%2B0ag5ZpZAVXgzMgyThK8eg8hN9rj%2FAfXlHwsPfc%3D.1764042327; FPAU=1.1.269741403.1764042329; FPLC=VYbzawrhJ8M%2B7FgKHErztm9PZ60kR0jcNyXTAn9mp%2FmgBl4QmmH47wBBWz%2BMJodMnQoZr6Oq%2FI5PNOjpvJsvchPAqa5tjpj4QazTWrxw5WnPV0cN2stgGLtOyZVnHA%3D%3D; _yjsu_yjad=1764042331.c0afb172-5742-4384-a456-f0f5d7a0958a; vid=v2025112422462146469107; SITESERVER=ID=LY04mnw0hwieGOv09EeaemhpJJzrfT35; pxcts=546c9658-c9b1-11f0-a34e-69c7942b3ee6; _pxvid=546c8b31-c9b1-11f0-a34d-8e57f743d3e4; ftr_blst_1h=1764042392703; __pxvid=5556a1c0-c9b1-11f0-a02c-964a5c6cd61f; AMP_TOKEN=%24NOT_FOUND; __gads=ID=283ff6de51d801b7:T=1764042754:RT=1764042754:S=ALNI_MbJVBAl_dJsmP8cp1QtaB_OGtRVOA; __gpi=UID=000012caffaf4714:T=1764042754:RT=1764042754:S=ALNI_MbKQRlX5FVNpZNcNA-X32FzDRez3A; __eoi=ID=3a8af5f990cddab4:T=1764042754:RT=1764042754:S=AA-AfjY84sSnkMwwdq6tid72GnIg; PL_CINFO=LY04mnw0hwieGOv09EeaemhpJJzrfT35~1764043198~v2; __cf_bm=Aw.tDmQUX_p2K5MBIkAhu4RAjMac8OuJkF_8EK1A7nY-1764044252-1.0.1.1-oqBHA.xDLxRcA44I4kCYCmAST7PZFsT3gq5l7vEP.a84mUO7fsvZo5IPa0xtrtmXbhDi.2H7py9BxgTSecEEx6iXY1jbvUtjrr2zMAt3gOI; _uetsid=30d98630c9b111f0b3c14b88bf810691; _uetvid=30d9c1c0c9b111f0a7a64d9ca9f255f2; aws-waf-token=e30fa59d-942b-42e5-9687-665a9ad1196c:EgoAkAMdaCD9AQAA:7AksrdMVRksGrIIF8kH/wOVo1EMmgSNeR3NZo/dtGnmc42VRZS/mzpH84A6H4kEwiKmbt0CJHmvrTCLefr7vaDFSefVcKAXOHitAvzgCcm/SCtnsn1Ui8XBYkrm5yu5ZFhbMTCRnB57gzOaPeJthLyFvd2e8HmTX4D+PQqk73Lrf3kG6nv8UGQXQe/u1d9d0Nrg5qUU/JCVKaR7/xnDln/O7PruGIn+uglpFYC4ZzCTiKNX1; bkng_sso_auth=CAIQm8CWywYaZhfP1v0FLXO7Hcn73jSmweuhPWATQEL8zyjARNinr43DMsO/QosB+rrvJf5NXrOjz3PrZN7NTfBxj6ToqShI+J/7xccUy5bk20YQ0pWT4k39JdH+x9RoywkHTKaewn7mGOaBw1uRRg==; wl_tracking=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ3bF9lbnRyeV9wb2ludCI6ImJjb21fbHAiLCJ3bF90b2tlbiI6Iloxc2tWU21OY3BSd3J6alZFZUVZT18wbkRPNDc1SERqQUlTVGxDY3J2dlF4TnpZME1EUTBORE0wIiwiaWF0IjoxNzY0MDQ0NDM1fQ.cqceiADDx9sypnihHezy2MDKLbjHdjpufit1hpio3mw; _ga_A12345=GS2.1.s1764042329$o1$g1$t1764044437$j60$l0$h2128091476; forterToken=efdf15f8914c4ddf983ec5d5cb64667a_1764044440380__UDF43-m4_17ck; bkng=11UmFuZG9tSVYkc2RlIyh9Yaa29%2F3xUOLbVA9iGwA%2BUSw%2BX5NzKntLYim%2F5p22TKSwrrWHSAzqLX%2BeJNmp72pr%2FZjvuGOeVVQM55QJq5rKLxSbNc99wGSra33wsFcykfIMRpm%2FDbG9q3R%2FkzfQ7%2FKhwuM%2BmLu9onU01i1ks2L3hYgKz%2BtLWWj7JXVp7Z6PBY2%2BQeKTU9DncaI%3D; Referral=CLICKID=https%3A%2F%2Fpackages.booking.com%2Fm%2Ffly%2Fsearch%2FAMS-LHR-20251125%2FLHR-AMS-20251202%2F%3Fcabin-class%3DECO%26amp%3Bamp%3Bno-date-search%3Dfalse%26amp%3Bamp%3Busp-cache-key%3D1913680e-207b-48f2&WEBENTRYTIME=11%2F24%2F2025%2023%3A20%3A43&ID=PACKAGES.BOOKING.COM&PRODUCTID=&SOURCEID=RT; _ga_DC72C50JN6=GS2.1.s1764042394$o1$g1$t1764044445$j60$l0$h0; _ga=GA1.2.1445946996.1764042327; OptanonConsent=isGpcEnabled=0&datestamp=Tue+Nov+25+2025+09%3A50%3A47+GMT%2B0530+(India+Standard+Time)&version=202508.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=NotLandingPage&groups=C0001%3A1&AwaitingReconsent=false&geolocation=US%3BMI; OptanonAlertBoxClosed=2025-11-25T04:20:47.450Z; _px3=f9d775f244687544c7941dfe40dd395f4934d50ccc358ce2d287e75a5e64fb51:9kasfJ6ys9z82ox1iUKXclmdDoGvV5eRv2ZhujweJRw8EViNdGdDpn19gUCOgPgWILXql/1vwNws1WJN3NvN3Q==:1000:8MDcnoR72kKpzHXr8NLZ9zbxf8gvfOzz83LxHj/dkncWlkb8Kyov1TEXwqvTGRXsXWch0TTYN5lHR6cWhdsqCUIrYsqWYmCeaM+Bo8kQhS3C+U8YLyntj0Ik9aCRiwvG+UzHtadYWBY0hC9VdJuZznk1x2ElRIgSR16mx0aBIDkiUNDlFnap9lqcy1xn1RnHe84XN6WcfyT5rc7qyMq83j632sNKYlguyirLUoZSgejNb8CLiy/9L0YBIQX/jUnIqMlMxUj6EQcVoEtbf3LwYSP8BB8T0ZOhEr2QZyXxkDSM5BwrBsWPZCxf2eaFbK3UBNYhgb0evNO90MXI/+HtWgtEIJMvIx8zJIgQwRqTFS/1H6YVBJiAo9tghMey6x5L+UNS4xEQs5FF2uH7o/tEWw==; _px2=eyJ1IjoiMWExNjVmMzAtYzliNi0xMWYwLWE0NWMtNDkwMmFhNGFkM2Y1IiwidiI6IjU0NmM4YjMxLWM5YjEtMTFmMC1hMzRkLThlNTdmNzQzZDNlNCIsInQiOjE3NjQwNDQ5ODU1MzQsImgiOiI2OGIzNDM1ZjRhZmU3YjA3ZmRhMTIwNmU0ODdhZTBlYTk5ZmFmNmQyYzlhYjJlNGZiNTBkZGU5M2EyMTE5YjdmIn0=; _pxde=25d34d1119ef68693d5be084494b92ed6dde7aacf1a9bbc810c0c8feb183abc3:eyJ0aW1lc3RhbXAiOjE3NjQwNDQ2ODU1MzQsImZfa2IiOjB9',
        }

        params = {
            'gqlOp': 'airSearchResp',
        }

        json_data = {
            'operationName': 'airSearchResp',
            'variables': {
                'input': {
                    'client': 'PCLN_FLIGHTS',
                    'requestId': f'{request_id}',
                    'searchId': None,
                    # 'clientSessionId': '964eabc3-9057-4cc8-ba05-88cd3e7c8a56',
                    'itineraryType': 'ROUND_TRIP',
                    'searchSessionKey': f'{session_key}',
                    'cache': None,
                    'allowAlternateDates': False,
                    'slices': [
                        {
                            'sliceId': 1,
                            'origins': [
                                {
                                    'location': f'{dept_code}',
                                    'type': f'{new_originType}',
                                },
                            ],
                            'destinations': [
                                {
                                    'location': f'{arrival_code}',
                                    'type': f'{des_type}',
                                },
                            ],
                            'departDate': f'{start_date}',
                            'sortOptions': [
                                'LOWEST_PRICE',
                            ],
                        },
                        {
                            'sliceId': 2,
                            'origins': [
                                {
                                    'location':f'{arrival_code}',
                                    'type': f'{des_type}',
                                },
                            ],
                            'destinations': [
                                {
                                    'location':f'{dept_code}',
                                    'type': f'{new_originType}',
                                },
                            ],
                            'departDate':f'{end_date}',
                            'sortOptions': [
                                'LOWEST_PRICE',
                            ],
                        },
                    ],
                    'seti': {
                        'AIR_SEARCH_SBS_TRANSFORM_FLYQL': True,
                    },
                    'expFlags': {
                        'AIR_ENABLE_CHILD_PRICING': False,
                        'enableLapInfants': False,
                        'AIR_LISTINGS_RESURFACE_SOPQ': True,
                    },
                    'plfCode': 'BKNGWL',
                    'isFireFly': True,
                    'isUSOnly': False,
                    'appCode': 'DESKTOP',
                    'requestType': 'BUNDLE_REQUEST',
                    'packageSearchQuery': {
                        'uspCacheKey': f'{new_cache}',
                        'flyComponentIndex': f_index,
                        'flyComponentKey': f'{fly_component}',
                        'enableBasicEconomyExclusion': False,
                    },
                    'filter': {
                        'sliceFilters': [
                            {
                                'sliceKey': f'{slice_keys}',
                                'sliceId': 1,
                                'attributes': [],
                                'selectedFareBrand': {
                                    'name': f'{name}',
                                    'avgPrice': prices,
                                    'isRecommended': False,
                                },
                            },
                            {
                                'sliceId': 2,
                                'numOfStops': stop,
                                'stopsFilterType': 'MAX',
                                'attributes': [],
                            },
                        ],
                        'exactDateFilters': [],
                        'type': 'SLICE_SELECTION',
                    },
                    'passengers': {
                        'adults': adults,
                        'children': 0,
                        'infants': 0,
                    },
                    'displayParameters': {
                        'sliceRefId': [
                            2,
                        ],
                        'lowerBound': 1,
                        'upperBound': 30,
                    },
                    'searchOptions': {
                        'preferredCarriers': None,
                        'excludedCarriers': None,
                        'maxLayoverDurationInMinutes': None,
                        'stopsFilterType': None,
                        'jetOnly': False,
                        'cabinClass': f'{new_cabin}',
                        'includeFusedItineraries': True,
                        'upsell': False,
                        'enablePreferredCabinClass': False,
                        'numOfRenderedListings': None,
                    },
                    'includeFareBasisCode': True,
                    'expressDeal': None,
                    'referrals': [
                        {
                            'external': {
                                'refClickId': '',
                                'refId': 'BKNGWL',
                                'referralSourceId': 'XM',
                            },
                        },
                    ],
                    'mergeItineraryList': True,
                    'uncheckFilterInitialRequest': False,
                },
            },
            'query': 'query airSearchResp($input:AirSearchReq){airSearchResp(input:$input){airline{code name smallImage}airport{code name city isoCountryCode state country}listingsMetaData{searchSessionKey requestId hasExpressDeal minimumRetailPrice nonStopPrice tripType lowerBound upperBound totalItineraries totalFilteredItineraries latencyHit selectedPackagePrice creditAvailableSummary{creditAvailable airlineName changeFee}}error{code desc message status reason reason_code}displayableCarriers listings{...on AirExpressDealsCandidates{isExpressDeal isFused id:exID itemKey priceKey sameDayDepartHoursBeforeTravel sameDayDepartMinsBeforeTravelDial tripType listingPosition exdOpenJaw:openJaw budgetSaver{tag longCopy shortCopy}totalPriceWithDecimal{dollar cents price}price{type currencyCode currencySymbol amount dollar cents}fareBrands{price{type amount}}slice{id sliceKey stopsText maximumStops cabinClass mayArriveNextDay carryOnBagAllowed carryOnBagOption allowedEquipment arrivalText partOfDay ancillaries{name inclusion description}arrivalWindow{start end exclusionStart exclusionEnd}departureWindow{start end exclusionStart exclusionEnd}origin{code openJawCopy}destination{code openJawCopy}alternateOriginAirport alternateDestinationAirport}pricingInfo{currencyCode totalFare:totalTripCost comparativeRetailPrice savings{inPercent inDollars}}pricingMerchandisings{value colorScheme}}...on AirListingsRtlItinerary{isExchangeFlight id itemKey priceKey hasRecommendedBundleProposal seatsAvailable isFused isBEC listingPosition fareBrands{priceKey isSelected ancillaryInclusionInfo pricing{amount text amountInFloat dollar cents}name ancillaries{name description tag offerType coreAttribute}price{type amount dollar cents strikeThroughInfo{strikeThroughPerPerson savings{amount inPercent inDollars inCents}}packagesPriceData{totalCost totalCostWithHotelMandatoryFees totalPayNow totalPayLater totalSavings totalStrikethrough totalCostPerTraveler originalCostPerTraveler totalHotelMandatoryFees roomMandatoryFees perPersonSavings totalCostPerTravelerWithFees}}isDowngrade seatsAvailable seatsAvailableText fareType}price{type currencyCode currencySymbol amount dollar cents creditSummary{creditAvailable creditApplied forfeitAmount changeFee}packagesPriceData{totalCost totalCostWithHotelMandatoryFees totalPayNow totalPayLater totalSavings totalStrikethrough totalCostPerTraveler originalCostPerTraveler totalHotelMandatoryFees roomMandatoryFees perPersonSavings totalCostPerTravelerWithFees}}allFareBrandNames marketingAirlines{code name image}airlines{marketingAirline name code image}slices{id merchandisingBadges{title colorScheme}sliceKey duration durationInMinutes stops isOvernight overnightDays displayText{operatedByText}departInfo{airport{code name isoCountryCode displayLocation}time{dateTime displayTime displayDate}}arrivalInfo{airport{code name isoCountryCode displayLocation}time{dateTime displayTime displayDate}}layoverInfo{id duration airport{code name}}segments{stopQuantity isOvernight seatsAvailable equipment id marketingAirline operatingAirline displayText{operatedByText}flightNumber formattedDate cabinClass isBEC duration isSubjectToGovtApproval departInfo{airport{code name}time{dateTime displayTime displayDate}}arrivalInfo{airport{code name}time{dateTime displayTime displayDate}}}}voidWindowInfo{timeStamp tzDesignator cancelTimeZone clientUTCDateTime hoursLeft}totalPriceWithDecimal{dollar cents price}operatedByAirlines{flightNumber airline}proposalComponents{type itemKey priceKey componentKey componentIndex hotelId}pricingMerchandisings{value colorScheme key}}}recommendedListings{...on AirExpressDealsCandidates{isExpressDeal isFused id:exID itemKey priceKey sameDayDepartHoursBeforeTravel sameDayDepartMinsBeforeTravelDial tripType listingPosition exdOpenJaw:openJaw budgetSaver{tag longCopy shortCopy}totalPriceWithDecimal{dollar cents price}price{type currencyCode currencySymbol amount dollar cents}fareBrands{price{type amount}}slice{id sliceKey stopsText maximumStops cabinClass mayArriveNextDay carryOnBagAllowed carryOnBagOption allowedEquipment arrivalText partOfDay ancillaries{name inclusion description}arrivalWindow{start end exclusionStart exclusionEnd}departureWindow{start end exclusionStart exclusionEnd}origin{code openJawCopy}destination{code openJawCopy}alternateOriginAirport alternateDestinationAirport}pricingInfo{currencyCode totalFare:totalTripCost comparativeRetailPrice savings{inPercent inDollars}}pricingMerchandisings{value colorScheme}}...on AirListingsRtlItinerary{isExchangeFlight id itemKey priceKey hasRecommendedBundleProposal seatsAvailable isFused isBEC listingPosition fareBrands{priceKey isSelected ancillaryInclusionInfo pricing{amount text amountInFloat dollar cents}name ancillaries{name description tag offerType coreAttribute}price{type amount dollar cents strikeThroughInfo{strikeThroughPerPerson savings{amount inPercent inDollars inCents}}packagesPriceData{totalCost totalCostWithHotelMandatoryFees totalPayNow totalPayLater totalSavings totalStrikethrough totalCostPerTraveler originalCostPerTraveler totalHotelMandatoryFees roomMandatoryFees perPersonSavings totalCostPerTravelerWithFees}}isDowngrade seatsAvailable seatsAvailableText fareType}price{type currencyCode currencySymbol amount dollar cents creditSummary{creditAvailable creditApplied forfeitAmount changeFee}packagesPriceData{totalCost totalCostWithHotelMandatoryFees totalPayNow totalPayLater totalSavings totalStrikethrough totalCostPerTraveler originalCostPerTraveler totalHotelMandatoryFees roomMandatoryFees perPersonSavings totalCostPerTravelerWithFees}}allFareBrandNames marketingAirlines{code name image}airlines{marketingAirline name code image}slices{id merchandisingBadges{title colorScheme}sliceKey duration durationInMinutes stops isOvernight overnightDays displayText{operatedByText}departInfo{airport{code name isoCountryCode displayLocation}time{dateTime displayTime displayDate}}arrivalInfo{airport{code name isoCountryCode displayLocation}time{dateTime displayTime displayDate}}layoverInfo{id duration airport{code name}}segments{stopQuantity isOvernight seatsAvailable equipment id marketingAirline operatingAirline displayText{operatedByText}flightNumber formattedDate cabinClass isBEC duration isSubjectToGovtApproval departInfo{airport{code name}time{dateTime displayTime displayDate}}arrivalInfo{airport{code name}time{dateTime displayTime displayDate}}}}voidWindowInfo{timeStamp tzDesignator cancelTimeZone clientUTCDateTime hoursLeft}totalPriceWithDecimal{dollar cents price}operatedByAirlines{flightNumber airline}proposalComponents{type itemKey priceKey componentKey componentIndex hotelId}pricingMerchandisings{value colorScheme key}}}filterDefaults{SORT_OPTIONS{primaryLabel value isSelected}DEFAULT_TAB_ITEMS{label name}NUM_OF_STOPS{primaryLabel value checked secondaryLabel wrapLabel disabled}AIRLINES{value primaryLabel secondaryLabel checked disabled}AIRPORTS{originAirports{value primaryLabel disabled checked secondaryLabel minPrice}destinationAirports{value primaryLabel disabled checked secondaryLabel minPrice}}TIME{sliceDurationMin sliceDurationMax inputDurationValue sliceRefId destinationCode originCode categories{takeoff{timebands{icon label timeRange disable}}landing{timebands{icon label timeRange disable}}duration{label min max value}}}DATE{value primaryLabel secondaryLabel checked disabled wrapLabel isExact}SLICE_ARRAY{sliceRefId minDuration maxDuration minTakeoffTime maxTakeoffTime minLandingTime maxLandingTime}ATTRIBUTES{value checked disabled primaryLabel}}}}',
        }
        time.sleep(self.delay)
        print("Fetch inbound flights")
        response = se.post(
            'https://packages.booking.com/pws/v0/pcln-graph/',
            params=params,
            headers=headers,
            json=json_data,
        )
        print(response.status_code)
        with open("file_4","w",encoding="utf-8") as f:
            f.write(response.text)
        return response.text,se

    def load_car_dynamic(self,se,encoded,adults):
        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-US,en;q=0.9',
            'cache-control': 'no-cache',
            'content-type': 'application/x-www-form-urlencoded',
            'origin': 'https://packages.booking.com',
            'pragma': 'no-cache',
            'priority': 'u=0, i',
            'referer': f'https://packages.booking.com/m/fly/search/{new_origin}-{new_des}-{new_departureDate}/{new_des}-{new_origin}-{new_returnDate}/?cabin-class={new_cabin}&no-date-search=false&usp-cache-key={new_cache}&cart-key={new_cart}&num-adults={adults}&search-type={new_type}&pkg-rguid={new_pkg}',
            'sec-ch-ua': '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Linux"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
            # 'cookie': 'pcm_consent=analytical%3Dtrue%26countryCode%3DUS%26consentId%3D19883db3-ee06-4d6d-a597-e4abf33dca0a%26consentedAt%3D2025-11-25T03%3A45%3A03.971Z%26expiresAt%3D2026-05-24T03%3A45%3A03.971Z%26implicit%3Dtrue%26marketing%3Dtrue%26regionCode%3DMI%26regulation%3Dnone%26legacyRegulation%3Dnone; cors_js=1; BJS=-; bkng_sso_ses=e30; bkng_sso_session=e30; _gid=GA1.2.331585285.1764042327; _gcl_au=1.1.269741403.1764042329; FPID=FPID2.2.yVvI%2B0ag5ZpZAVXgzMgyThK8eg8hN9rj%2FAfXlHwsPfc%3D.1764042327; FPAU=1.1.269741403.1764042329; FPLC=VYbzawrhJ8M%2B7FgKHErztm9PZ60kR0jcNyXTAn9mp%2FmgBl4QmmH47wBBWz%2BMJodMnQoZr6Oq%2FI5PNOjpvJsvchPAqa5tjpj4QazTWrxw5WnPV0cN2stgGLtOyZVnHA%3D%3D; _yjsu_yjad=1764042331.c0afb172-5742-4384-a456-f0f5d7a0958a; vid=v2025112422462146469107; SITESERVER=ID=LY04mnw0hwieGOv09EeaemhpJJzrfT35; pxcts=546c9658-c9b1-11f0-a34e-69c7942b3ee6; _pxvid=546c8b31-c9b1-11f0-a34d-8e57f743d3e4; ftr_blst_1h=1764042392703; __pxvid=5556a1c0-c9b1-11f0-a02c-964a5c6cd61f; AMP_TOKEN=%24NOT_FOUND; __gads=ID=283ff6de51d801b7:T=1764042754:RT=1764042754:S=ALNI_MbJVBAl_dJsmP8cp1QtaB_OGtRVOA; __gpi=UID=000012caffaf4714:T=1764042754:RT=1764042754:S=ALNI_MbKQRlX5FVNpZNcNA-X32FzDRez3A; __eoi=ID=3a8af5f990cddab4:T=1764042754:RT=1764042754:S=AA-AfjY84sSnkMwwdq6tid72GnIg; _uetsid=30d98630c9b111f0b3c14b88bf810691; _uetvid=30d9c1c0c9b111f0a7a64d9ca9f255f2; aws-waf-token=e30fa59d-942b-42e5-9687-665a9ad1196c:EgoAkAMdaCD9AQAA:7AksrdMVRksGrIIF8kH/wOVo1EMmgSNeR3NZo/dtGnmc42VRZS/mzpH84A6H4kEwiKmbt0CJHmvrTCLefr7vaDFSefVcKAXOHitAvzgCcm/SCtnsn1Ui8XBYkrm5yu5ZFhbMTCRnB57gzOaPeJthLyFvd2e8HmTX4D+PQqk73Lrf3kG6nv8UGQXQe/u1d9d0Nrg5qUU/JCVKaR7/xnDln/O7PruGIn+uglpFYC4ZzCTiKNX1; wl_tracking=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ3bF9lbnRyeV9wb2ludCI6ImJjb21fbHAiLCJ3bF90b2tlbiI6Iloxc2tWU21OY3BSd3J6alZFZUVZT18wbkRPNDc1SERqQUlTVGxDY3J2dlF4TnpZME1EUTBORE0wIiwiaWF0IjoxNzY0MDQ0NDM1fQ.cqceiADDx9sypnihHezy2MDKLbjHdjpufit1hpio3mw; _ga_A12345=GS2.1.s1764042329$o1$g1$t1764044437$j60$l0$h2128091476; forterToken=efdf15f8914c4ddf983ec5d5cb64667a_1764044440380__UDF43-m4_17ck; _ga_DC72C50JN6=GS2.1.s1764042394$o1$g1$t1764044445$j60$l0$h0; _ga=GA1.2.1445946996.1764042327; OptanonConsent=isGpcEnabled=0&datestamp=Tue+Nov+25+2025+09%3A50%3A47+GMT%2B0530+(India+Standard+Time)&version=202508.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=NotLandingPage&groups=C0001%3A1&AwaitingReconsent=false&geolocation=US%3BMI; OptanonAlertBoxClosed=2025-11-25T04:20:47.450Z; PL_CINFO=LY04mnw0hwieGOv09EeaemhpJJzrfT35~1764044910~v2; Referral=CLICKID=https%3A%2F%2Fpackages.booking.com%2Fm%2Ffly%2Fsearch%2FAMS-LHR-20251125%2FLHR-AMS-20251202%2F%3Fcabin-class%3DECO%26amp%3Bamp%3Bamp%3Bno-date-search%3Dfalse%26amp%3Bamp%3Bamp%3Busp-cache-key%3D191368&WEBENTRYTIME=11%2F24%2F2025%2023%3A28%3A33&ID=PACKAGES.BOOKING.COM&PRODUCTID=&SOURCEID=RT; __cf_bm=Ol9_.RTyo9NsL1JLFxkE.GhLUBxhBmhcbsAffGRwSBM-1764045167-1.0.1.1-giwGuywiGxB0_5jYMrqcWjBS5RTy5QEVTD90YmM3iLVcuZTh.Vv7a.W6Tl2I78jYRSbcxjv_rkVVh3YlxFwJsuengRJs2Ro7EEINdnj0AqA; _px3=ae3defcfeded4877177e32abde5bb5a7b100779aa8455f10c046e30238c32338:4BZ8Zv/586gBTbuoE8g3ApQS/1bynaIk5MuNbCh0NRpHNPwMymlXnFCnxQ2Y63jbK43V3dVzfE7ropwNC6rr9g==:1000:XvqO1T6S2WGVKaTu+MJxoI/q6Ik5kY6HFOqdwrC5zjk9A8vODPysaHJs0AdD7KWlZ7MT8yLqDTTOly0aaoMVNHKGB+63t4aLHlZTJdlJMk0LVWoQNcAtk9Pmkv4G0UnKopGF8s3X5AdUegDgFHty1M4QcOj7WSvnzK9nw0Auwhw5b4NWo3HnkchjlCi7zg2oy5UV/uZZ95jJkFvX+PZFa9lVSLeDQqtHi7pik439bXt3E216Np5uI6eQ3AAwD+ReVt7KPPceb9Z3DzE3OddO6IJwW59kYNAb7pD9qegkML3SknR/PTGeX4zQVaKC7iLlB2TNdlt3X6t95jFzkdcJ2kcLXGryIfuF0mN3oDCmI9EQKxGPuuROgm8hTGyEPCU7bztMw9e7ZoW6sW5C4na5mw==; _px2=eyJ1IjoiMWExNjVmMzAtYzliNi0xMWYwLWE0NWMtNDkwMmFhNGFkM2Y1IiwidiI6IjU0NmM4YjMxLWM5YjEtMTFmMC1hMzRkLThlNTdmNzQzZDNlNCIsInQiOjE3NjQwNDU5NTE1MjQsImgiOiIxYjcyNWM0Njk4OWE1OGU4NjAzZDdkYjgwNDM3NGM0YmIyNDZkYzViZGFmYzFhZmI5OTQ4NjQ5N2QzZGU2YTAzIn0=; _pxde=81e628649c9d4f2f7416498dfa89f3d1a1fd571f9e41938f6a10025461be4068:eyJ0aW1lc3RhbXAiOjE3NjQwNDU2NTE1MjQsImZfa2IiOjB9; bkng=11UmFuZG9tSVYkc2RlIyh9Yaa29%2F3xUOLbbmD9q%2B5pe3U1JiRGSIeRNmAD%2FwPU478ReqO2LYUAfN8Go49isTdJs4dD6SFRSnnPb3973KfS%2BiJ9XN9ycgdeJIVgL%2B4zvxQ4qs5gw1nzE65YBy6FTTPIm8FUWBUXqCcvwIeVIBrrJSeOqNUcqWsxSELx2zk65arNG4HQ8Bd8Rek%3D; bkng_sso_auth=CAIQm8CWywYaZu3dEMuwr7HBrl7p/aHqk+noN/aoI6qmHn4kUk8k3Fj685sHkVoCL376ys3cgmJNqgFhXgPu5CiVK17qozXgPQnhn0SVOqlfHVkM800TZhflXW7z4jkHcG0yG2WZ6hogpTXXYOylUg==',
        }

        params = {
            'pkg-rguid': f'{new_pkg}',
        }
        # data = 'pivotKey=FLY-197641&components=[{"index":1,"type":"FLY","key":"FLY-197641","itemKey":"e2347d46611d4089a224c557c7a0568b","priceKey":"P-CgwKBkJLTkdXTBICWE0SBAgCEAEanAFDZ0oyTVJJa05qRXpNRGs0WXpjdE1EZzFaQzAwTVRGakxXRXdOakV0T1RZd1pEVTVNamhoTldWa0dBRWlCME5NUVZOVFNVTXFCUWpfQXhBQk1nVm5kWE5sTkRvd1YwOVNTMFpNVDFkZlNVUmZZMlpqWXpGak1UVXRPV0ptTXkwMFlXWmxMV0k0T1RVdE9XUmhNemcxTWpKaU9UbG0gASqBAQj_Axo9CAESOQgBEhAyMDI1LTExLTE4VDIxOjAwGhAyMDI1LTExLTE4VDIxOjE1IgNBTVMqA0xIUjIDNDQ3OgJCQRo9CAISOQgCEhAyMDI1LTExLTI1VDEyOjQ1GhAyMDI1LTExLTI1VDE1OjEwIgNMSFIqA0FNUzIDNDM4OgJCQTIxCAESLQoBARITCAESA0VDTxoBUSIHUTdNMFowSBITCAISA0VDTxoBUSIHUU1NMFowSA","flyAncillary":{"bags":[]}},{"index":2,"type":"DRIVE","key":"DRIVE-703215","itemKey":"MCMR-GI-LHR-GI-LHR-181125-1000-251125-1000","priceKey":"LHR~LHR~RM~Y~~19a9603c63b~~refCode-26-854d7a9a-cc0c-4288-bddd-2033d77ed468~20251118T10:00~20251125T10:00~GI~MCMR~USD~105.48~~~~~96.69~116.03~~~N~ed17dbb6-d921-4328-9747-3474cf5b208c~~80.05~GBP*"}]&totalCost=596.18&cartKey=a1cdfcef-7799-47a1-97ac-e21829c8568a&uspCacheKey=c32381e7-7b0b-4b3c-83f5-5aaa5fea86de&flyArrivalDateTime=2025-11-18T21:15:00&flyDepartDateTime=2025-11-25T12:45:00&flyArrivalAirport=LHR&flyArrivalAirportName=Heathrow Airport&flyReturnFlightDepartAirport=LHR&flyReturnFlightDepartAirportName=Heathrow Airport'


        time.sleep(self.delay)
        print("fetch cab dynamics")
        response = se.post(
            'https://packages.booking.com/shop/search/redirect',
            params=params,
            headers=headers,
            data=encoded,
        )
        print (response.status_code)

        with open("file_5","w",encoding="utf-8") as f:
            f.write(response.text)
        match = re.search(r'window.__PRELOADED_STATE__=(.*?)\s+window',response.text).group(1)
        return match,se
    
    def load_cars(self,se,new_cguid,drive_component,new_prices,avg_price,arrival_code,out_arrival_formatted,dept_formatted,adults,currency,pos):
        headers = {
            'accept': 'application/json, text/plain, */*',
            'accept-language': 'en-US,en;q=0.9',
            'apollographql-client-name': 'drive-search-responsive',
            'apollographql-client-version': 'main-0.0.444',
            'cache-control': 'no-cache',
            'content-type': 'application/json',
            # 'newrelic': 'eyJ2IjpbMCwxXSwiZCI6eyJ0eSI6IkJyb3dzZXIiLCJhYyI6IjI0MDYzNTUiLCJhcCI6IjIzMDY5MjQ0MSIsImlkIjoiOTI4OTkwOGY1OTAxMzAzOCIsInRyIjoiMjU2MDRlNDk4Mzc1NzQ2MmMwN2NiMWVlNDFhMjNiZmMiLCJ0aSI6MTc2NDA0NTgwMDMwMH19',
            'origin': 'https://packages.booking.com',
            'pragma': 'no-cache',
            'priority': 'u=1, i',
            'referer':'https://packages.booking.com',
            # 'referer': f'https://packages.booking.com/rentalcars/listings/{new_des}/{new_des}/{dept_formatted}/{arr_formatted}/bundlelist?componentKey={drive_component}&index=2&uspCacheKey={new_cache}&cartKey={new_cart}&travelers=2&pkgDetails={new_pkgDet}&tripType=1&pickupLocation={new_des}&pkg-rguid={new_pkg}',
            'rguid': f'{new_pkg}',
            'sec-ch-ua': '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Linux"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            # 'traceparent': '00-25604e4983757462c07cb1ee41a23bfc-9289908f59013038-01',
            # 'tracestate': '2406355@nr=0-1-2406355-230692441-9289908f59013038----1764045800300',
            'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
            # 'x-newrelic-id': 'VgIHV1VWDRACV1FUDgABUlY=',
            # 'x-pcln-search-source': 'appname:drive-pagename:listing-searchtype:ugs',
            # 'cookie': 'pcm_consent=analytical%3Dtrue%26countryCode%3DUS%26consentId%3D19883db3-ee06-4d6d-a597-e4abf33dca0a%26consentedAt%3D2025-11-25T03%3A45%3A03.971Z%26expiresAt%3D2026-05-24T03%3A45%3A03.971Z%26implicit%3Dtrue%26marketing%3Dtrue%26regionCode%3DMI%26regulation%3Dnone%26legacyRegulation%3Dnone; cors_js=1; BJS=-; bkng_sso_ses=e30; bkng_sso_session=e30; _gid=GA1.2.331585285.1764042327; _gcl_au=1.1.269741403.1764042329; FPID=FPID2.2.yVvI%2B0ag5ZpZAVXgzMgyThK8eg8hN9rj%2FAfXlHwsPfc%3D.1764042327; FPAU=1.1.269741403.1764042329; FPLC=VYbzawrhJ8M%2B7FgKHErztm9PZ60kR0jcNyXTAn9mp%2FmgBl4QmmH47wBBWz%2BMJodMnQoZr6Oq%2FI5PNOjpvJsvchPAqa5tjpj4QazTWrxw5WnPV0cN2stgGLtOyZVnHA%3D%3D; _yjsu_yjad=1764042331.c0afb172-5742-4384-a456-f0f5d7a0958a; vid=v2025112422462146469107; SITESERVER=ID=LY04mnw0hwieGOv09EeaemhpJJzrfT35; pxcts=546c9658-c9b1-11f0-a34e-69c7942b3ee6; _pxvid=546c8b31-c9b1-11f0-a34d-8e57f743d3e4; ftr_blst_1h=1764042392703; __pxvid=5556a1c0-c9b1-11f0-a02c-964a5c6cd61f; AMP_TOKEN=%24NOT_FOUND; __gads=ID=283ff6de51d801b7:T=1764042754:RT=1764042754:S=ALNI_MbJVBAl_dJsmP8cp1QtaB_OGtRVOA; __gpi=UID=000012caffaf4714:T=1764042754:RT=1764042754:S=ALNI_MbKQRlX5FVNpZNcNA-X32FzDRez3A; __eoi=ID=3a8af5f990cddab4:T=1764042754:RT=1764042754:S=AA-AfjY84sSnkMwwdq6tid72GnIg; _uetsid=30d98630c9b111f0b3c14b88bf810691; _uetvid=30d9c1c0c9b111f0a7a64d9ca9f255f2; aws-waf-token=e30fa59d-942b-42e5-9687-665a9ad1196c:EgoAkAMdaCD9AQAA:7AksrdMVRksGrIIF8kH/wOVo1EMmgSNeR3NZo/dtGnmc42VRZS/mzpH84A6H4kEwiKmbt0CJHmvrTCLefr7vaDFSefVcKAXOHitAvzgCcm/SCtnsn1Ui8XBYkrm5yu5ZFhbMTCRnB57gzOaPeJthLyFvd2e8HmTX4D+PQqk73Lrf3kG6nv8UGQXQe/u1d9d0Nrg5qUU/JCVKaR7/xnDln/O7PruGIn+uglpFYC4ZzCTiKNX1; wl_tracking=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ3bF9lbnRyeV9wb2ludCI6ImJjb21fbHAiLCJ3bF90b2tlbiI6Iloxc2tWU21OY3BSd3J6alZFZUVZT18wbkRPNDc1SERqQUlTVGxDY3J2dlF4TnpZME1EUTBORE0wIiwiaWF0IjoxNzY0MDQ0NDM1fQ.cqceiADDx9sypnihHezy2MDKLbjHdjpufit1hpio3mw; _ga_A12345=GS2.1.s1764042329$o1$g1$t1764044437$j60$l0$h2128091476; forterToken=efdf15f8914c4ddf983ec5d5cb64667a_1764044440380__UDF43-m4_17ck; _ga_DC72C50JN6=GS2.1.s1764042394$o1$g1$t1764044445$j60$l0$h0; _ga=GA1.2.1445946996.1764042327; OptanonConsent=isGpcEnabled=0&datestamp=Tue+Nov+25+2025+09%3A50%3A47+GMT%2B0530+(India+Standard+Time)&version=202508.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=NotLandingPage&groups=C0001%3A1&AwaitingReconsent=false&geolocation=US%3BMI; OptanonAlertBoxClosed=2025-11-25T04:20:47.450Z; PL_CINFO=LY04mnw0hwieGOv09EeaemhpJJzrfT35~1764044910~v2; __cf_bm=Ol9_.RTyo9NsL1JLFxkE.GhLUBxhBmhcbsAffGRwSBM-1764045167-1.0.1.1-giwGuywiGxB0_5jYMrqcWjBS5RTy5QEVTD90YmM3iLVcuZTh.Vv7a.W6Tl2I78jYRSbcxjv_rkVVh3YlxFwJsuengRJs2Ro7EEINdnj0AqA; _px3=ae3defcfeded4877177e32abde5bb5a7b100779aa8455f10c046e30238c32338:4BZ8Zv/586gBTbuoE8g3ApQS/1bynaIk5MuNbCh0NRpHNPwMymlXnFCnxQ2Y63jbK43V3dVzfE7ropwNC6rr9g==:1000:XvqO1T6S2WGVKaTu+MJxoI/q6Ik5kY6HFOqdwrC5zjk9A8vODPysaHJs0AdD7KWlZ7MT8yLqDTTOly0aaoMVNHKGB+63t4aLHlZTJdlJMk0LVWoQNcAtk9Pmkv4G0UnKopGF8s3X5AdUegDgFHty1M4QcOj7WSvnzK9nw0Auwhw5b4NWo3HnkchjlCi7zg2oy5UV/uZZ95jJkFvX+PZFa9lVSLeDQqtHi7pik439bXt3E216Np5uI6eQ3AAwD+ReVt7KPPceb9Z3DzE3OddO6IJwW59kYNAb7pD9qegkML3SknR/PTGeX4zQVaKC7iLlB2TNdlt3X6t95jFzkdcJ2kcLXGryIfuF0mN3oDCmI9EQKxGPuuROgm8hTGyEPCU7bztMw9e7ZoW6sW5C4na5mw==; _px2=eyJ1IjoiMWExNjVmMzAtYzliNi0xMWYwLWE0NWMtNDkwMmFhNGFkM2Y1IiwidiI6IjU0NmM4YjMxLWM5YjEtMTFmMC1hMzRkLThlNTdmNzQzZDNlNCIsInQiOjE3NjQwNDU5NTE1MjQsImgiOiIxYjcyNWM0Njk4OWE1OGU4NjAzZDdkYjgwNDM3NGM0YmIyNDZkYzViZGFmYzFhZmI5OTQ4NjQ5N2QzZGU2YTAzIn0=; _pxde=81e628649c9d4f2f7416498dfa89f3d1a1fd571f9e41938f6a10025461be4068:eyJ0aW1lc3RhbXAiOjE3NjQwNDU2NTE1MjQsImZfa2IiOjB9; bkng=11UmFuZG9tSVYkc2RlIyh9Yaa29%2F3xUOLbbmD9q%2B5pe3U1JiRGSIeRNmAD%2FwPU478ReqO2LYUAfN8Go49isTdJs4dD6SFRSnnPb3973KfS%2BiJ9XN9ycgdeJIVgL%2B4zvxQ4qs5gw1nzE65YBy6FTTPIm8FUWBUXqCcvwIeVIBrrJSeOqNUcqWsxSELx2zk65arNG4HQ8Bd8Rek%3D; bkng_sso_auth=CAIQm8CWywYaZu3dEMuwr7HBrl7p/aHqk+noN/aoI6qmHn4kUk8k3Fj685sHkVoCL376ys3cgmJNqgFhXgPu5CiVK17qozXgPQnhn0SVOqlfHVkM800TZhflXW7z4jkHcG0yG2WZ6hogpTXXYOylUg==; Referral=CLICKID=https%3A%2F%2Fpackages.booking.com%2Fm%2Ffly%2Fsearch%2FAMS-LHR-20251125%2FLHR-AMS-20251202%2F%3Fcabin-class%3DECO%26amp%3Bamp%3Bno-date-search%3Dfalse%26amp%3Bamp%3Busp-cache-key%3D1913680e-207b-48f2&WEBENTRYTIME=11%2F24%2F2025%2023%3A43%3A17&ID=PACKAGES.BOOKING.COM&PRODUCTID=&SOURCEID=RT; selcur=USD',
        }

        params = {
            'gqlOp': 'uspSearch',
            'locale': 'en-us',
            'rguid': f'{new_pkg}',
            'cguid': f'{new_cguid}',
        }

        json_data = {
            'operationName': 'uspSearch',
            'query': 'query uspSearch($authToken: String, $pickupDateTime: String!, $returnDateTime: String!, $apc: String, $clientCountryCode: String, $combineRates: Boolean, $currencyCode: String, $detailsKey: String, $driveComponentKey: String, $ipaddr: String, $isAirportSearch: Boolean, $isPackage: Boolean, $isUsOrCa: Boolean, $isSignedIn: Boolean, $lang: String, $minNumFilterItems: Int, $offerToken: String, $onlyExpressDeals: Boolean, $paidSearchCode: String, $partnerCodes: String, $partnerCollections: String, $partnerCorpDiscountCode: String, $partnerCorpDiscountNumbers: String, $partnerLoyaltyCodes: String, $partnerPromotionCode: String, $partnerPromotionCodes: String, $partnerRateCode: String, $partnerRateCodes: String, $partnerRefId: String, $partnerSourceId: String, $plfCode: String, $queryType: String!, $rateOptions: RcRateOptionsInput, $removePartner: String, $removeVehicleId: String, $rguid: String, $securityDeposit: String, $sessionKey: String!, $sort: String, $sourceId: String!, $totalCost: Float, $totalCostPerTraveler: Float, $travelers: RcTravelersInput!, $useDailyPrice: Boolean, $uspPickupLocation: RcLocationInput!, $uspReturnLocation: RcLocationInput!, $vehicleCodes: String) {\n  uspSearch(\n    pickupDateTime: $pickupDateTime\n    returnDateTime: $returnDateTime\n    pickupLocation: $uspPickupLocation\n    returnLocation: $uspReturnLocation\n    apc: $apc\n    authToken: $authToken\n    clientCountryCode: $clientCountryCode\n    combineRates: $combineRates\n    currencyCode: $currencyCode\n    detailsKey: $detailsKey\n    driveComponentKey: $driveComponentKey\n    ipaddr: $ipaddr\n    isAirportSearch: $isAirportSearch\n    isPackage: $isPackage\n    isSignedIn: $isSignedIn\n    isUsOrCa: $isUsOrCa\n    lang: $lang\n    minNumFilterItems: $minNumFilterItems\n    offerToken: $offerToken\n    onlyExpressDeals: $onlyExpressDeals\n    paidSearchCode: $paidSearchCode\n    partnerCodes: $partnerCodes\n    partnerCollections: $partnerCollections\n    partnerCorpDiscountCode: $partnerCorpDiscountCode\n    partnerCorpDiscountNumbers: $partnerCorpDiscountNumbers\n    partnerLoyaltyCodes: $partnerLoyaltyCodes\n    partnerPromotionCode: $partnerPromotionCode\n    partnerPromotionCodes: $partnerPromotionCodes\n    partnerRateCode: $partnerRateCode\n    partnerRateCodes: $partnerRateCodes\n    partnerRefId: $partnerRefId\n    partnerSourceId: $partnerSourceId\n    plfCode: $plfCode\n    queryType: $queryType\n    rateOptions: $rateOptions\n    removePartner: $removePartner\n    removeVehicleId: $removeVehicleId\n    rguid: $rguid\n    securityDeposit: $securityDeposit\n    sessionKey: $sessionKey\n    sourceId: $sourceId\n    totalCost: $totalCost\n    totalCostPerTraveler: $totalCostPerTraveler\n    travelers: $travelers\n    useDailyPrice: $useDailyPrice\n    vehicleCodes: $vehicleCodes\n  ) {\n    isOneWay\n    pickupDateTime\n    pickupTime\n    returnDateTime\n    returnTime\n    totalCost\n    totalCostPerTraveler\n    airports {\n      airportCode\n      city\n      countryName\n      displayName\n      distances {\n        distanceType\n        miles\n      }\n      fullDisplayName\n      isoCountryCode\n      latitude\n      longitude\n      provinceCode\n    }\n    counterRatings {\n      partnerLocations {\n        id\n        averageRating\n        numberOfReviews\n        ratings {\n          ratingCategoryType\n          numberOfReviews\n          rating\n          text\n        }\n      }\n      categories {\n        ratingCategoryType\n        ratingLabel\n      }\n    }\n    filters {\n      id\n      allFiltersLabel\n      analyticsAction\n      heading\n      filterItems {\n        id\n        analyticsAction\n        analyticsEvent\n        analyticsLabel\n        count\n        currency\n        currencyCode\n        filterGroupDisplayOrder\n        filterGroupId\n        filterGroupLabel\n        filterId\n        imageUrl\n        key\n        label\n        labelDescription\n        maxBagCapacity\n        maxPeopleCapacity\n        minPrice\n        minTotalPrice\n        priceEnd\n        priceRange\n        priceStart\n        vehicleCodes\n      }\n    }\n    gaData {\n      advancedPurchase\n      apAndLos\n      lengthOfStay\n    }\n    packageComponents\n    partnerLocations {\n      address {\n        addressLine1\n        cityName\n        countryName\n        isoCountryCode\n        postalCode\n        provinceCode\n      }\n      airportCode\n      airportCounterType\n      bookingAirportCounterType\n      id\n      latitude\n      longitude\n      partnerCode\n      partnerLocationCode\n    }\n    vehicles(sort: $sort) {\n      dealType\n      id\n      itemKey\n      score\n      dealCampaign\n      groupId\n      categoryIds\n      code\n      name\n      nameDisplay\n      numRentalDays\n      expressLogos {\n        name\n        image88X44\n        partnerCode\n      }\n      example\n      exampleDisplay\n      imageUrl\n      isExactMakeAndModel\n      isPreRegistrationSupported\n      isPreRegistrationRequired\n      isRequestedRate\n      isSkipCounterSupported\n      preCheckInDisplay\n      preCheckInDescriptionDisplay\n      partner {\n        name\n        nameShort\n        code\n        url\n      }\n      vehicleHighlights {\n        type\n        label\n      }\n      vehicleFeatures {\n        bagCapacity\n        peopleCapacity\n        partnerChoiceVehicle\n        mileage\n        mileageUnit\n        isAC\n        isHybrid\n        isUnlimitedMileage\n        isLimitedForLocalRenter\n        isPayAtBooking\n        transmission\n        fuelType\n      }\n      pickupLocation {\n        locationId\n        displayName\n        airportCode\n        counterRating\n        counterType\n        counterDisplayName\n        cityName\n        city\n        countryCode\n        countryName\n        lat\n        line1\n        lng\n        postalCode\n        provinceCode\n        distanceFromSearchLocation\n        isExactAddress\n        isExactAddressDisplay\n      }\n      returnLocation {\n        locationId\n        displayName\n        airportCode\n        counterType\n        counterDisplayName\n        isExactAddress\n        isExactAddressDisplay\n      }\n      rate {\n        isPrepay\n        currencyCode\n        currencySymbol\n        strikeTotalPrice\n        totalPrice\n        isFreeCancellation\n        detailsKey\n        dailyPrice\n        dailyPricePrefix\n        ratePlan\n        rateDistance {\n          extraChargePerUnit\n        }\n        isCancellationAllowed\n        isCreditCardRequired\n        isVip\n        tags\n        couponSavingsPercent\n        couponSavingsDaily\n        couponSavingsTotal\n      }\n      secretText\n      packagePriceFromUsp {\n        currencyCode\n        currencySymbol\n        originalCostPerTraveler\n        roomMandatoryFees\n        totalCost\n        totalCostPerTraveler\n        totalCostWithHotelMandatoryFees\n        totalHotelMandatoryFees\n        totalPayLater\n        totalPayNow\n        totalSavings\n        totalStrikethrough\n        totalStrikePriceStandalone\n      }\n    }\n  }\n}',
            'variables': {
                'detailsKey': '',
                'driveComponentKey': f'{drive_component}',
                'queryType': 'AIRPORT',
                'sessionKey': f'{new_cache}',
                'travelers': {
                    'adults': adults,
                },
                'totalCost': new_prices,
                'totalCostPerTraveler': avg_price,
                'uspPickupLocation': {
                    'airportCode':f'{arrival_code}',
                },
                'uspReturnLocation': {
                    'airportCode': f'{arrival_code}',
                },
                # 'clientDate': '1764045800294',
                'sort': 'SCORE',
                'combineRates': True,
                'apc': 'DESKTOP',
                'disableDriveCheckout': True,
                'isPosIntl': False,
                'lang': 'en-us',
                'locale': 'en-us',
                'plfCode': 'BKNGWL',
                'rguid': f'{new_pkg}',
                'sourceId': 'PKGFLEX',
                'useDailyPrice': True,
                'clientCountryCode': pos,
                'couponCode': '',
                'currencyCode': currency,
                'dct': '',
                'dealCampaigns': '',
                'discountPartnerCode': '',
                'driverAge': '',
                'id': '',
                'ipaddr': '',
                'includePeerToPeer': True,
                'limitPeerToPeer': True,
                'offerToken': '',
                'paidSearchCode': '',
                'partnerCollections': '',
                'partnerCorpDiscountCode': '',
                'partnerCorpDiscountNumbers': '',
                'partnerLoyaltyCodes': '',
                'partnerPromotionCode': '',
                'partnerPromotionCodes': '',
                'partnerRateCode': '',
                'partnerRateCodes': '',
                'partnerRefId': 'BKNGWL',
                'partnerSourceId': 'XM',
                'preferredPartnerCode': '',
                'rates': '',
                'removePartner': '',
                'removeVehicleId': '',
                'securityDeposit': '',
                'seti': [],
                'isSignedIn': False,
                'authToken': '',
                'isPackage': True,
                'pickupDateTime': f'{out_arrival_formatted}',
                'returnDateTime': f'{dept_formatted}',
                'isAirportSearch': True,
                'isUsOrCa': False,
                'pickupLocation': f'{new_des}',
                'returnLocation': f'{new_des}',
            },
        }
        time.sleep(self.delay)
        print("Fetch cab listings")
        response = se.post(
            'https://packages.booking.com/pws/v0/pcln-graph/',
            params=params,
            headers=headers,
            json=json_data,
        )
        print(response.status_code)
        with open("file_final","w",encoding="utf-8") as f:
            f.write(response.text)
        return response.text,se

    def main(self,results_list):
        global new_cache,new_cart,new_pkg,new_cabin,new_type,new_origin,new_originType,new_des,des_type,new_departureDate,new_returnDate
        se = requests.session()
        for messages in results_list:
                refid            = messages[0]
                # market_id        = messages[1]
                departdate       = messages[1] #"20251125" #str(messages[2])
                returndate       = messages[2] #"20251130" #str(messages[3])
                occupancy        = messages[3] #messages[4]
                travelers        = {"adults": int(occupancy), "childrens":0, "infants":0}
                # max_hotels       = messages[4] #messages[5]
                # hotels_id        = messages[6]
                # air_seat_type    = messages[7].strip()
                # flight_selection = messages[8].strip()
                # vehicle_model    = messages[9].strip()
                currency         = messages[4] #"USD" #messages[10].strip()
                # shop_type        = messages[11].strip()
                pos              = messages[5] #"US"#messages[12].strip()
                origin           = messages[6]
                destination      = messages[7] #"LHR" #messages[14].strip()
                # room_type        = messages[15].strip()
                # car_company      = messages[16].strip()
                # site             = messages[17].strip()
                # vehicle_type     = messages[18].strip()
                # marketed_airline = messages[19].s trip()
                adults = travelers['adults']
                new_origin = origin 
                new_originType = "AIRPORT"
                new_des = destination 
                des_type = "AIRPORT"
                new_departureDate = departdate
                new_returnDate = returndate
                fetch_dynamic,se = self.load_dynamic(se,adults)
                new_cache=re.search(r'usp-cache-key=([a-zA-Z0-9\-]+)',fetch_dynamic).group(1)
                new_cart=re.search(r'cart-key=([a-zA-Z0-9\-]+)',fetch_dynamic).group(1)
                new_pkg=re.search(r'pkg-rguid=([a-zA-Z0-9\-]+)',fetch_dynamic).group(1)
                new_type=re.search(r'search-type=([a-zA-Z0-9\-]+)',fetch_dynamic).group(1)
                new_cabin = re.search(r'cabin-class=([A-Z]+)', fetch_dynamic).group(1)
                Final=[]
                observation_data = datetime.utcnow().strftime('%Y-%m-%d %H:%M')
                observation_date,observation_time = observation_data.split(' ')

                fetch_outbound_flights,se = self.load_outboundfl(se,adults)
                data=json.loads(fetch_outbound_flights)

                new_cguid=data['pclnBootstrapData']['requestLocals']['featuresContext']['cGUID']
                request_id=data['airSearchRequestModel']['requestId']
                session_key=data['flySearchResponseData']['searchSessionKey']
                comp_source=data['pclnBootstrapData']['partner']['name']
                comp_region=data['pclnBootstrapData']['locale']['regionName']
                comp_area=data['pclnBootstrapData']['locale']['city']
                total_cost=99999999999
                out_path = ''

                for min_price in data['listings']['response']:
                    if min_price["totalPriceWithDecimal"]['price']<total_cost:
                        total_cost=min_price["totalPriceWithDecimal"]['price']
                        out_path = min_price
                    else:
                        continue

                outbound_route=[]
                marketing_airlines=[]
                flight_number=[]
                out_bound_duration=out_path['slices'][0]['durationInMinutes']
                out_hrs=int(out_bound_duration)//60
                out_mins=int(out_bound_duration)%60
                out_flight_duration=f'{out_hrs:02d}:{out_mins:02d}'
                slice_keys=out_path['slices'][0]['sliceKey'] 
                stop=out_path['slices'][0]['stops']
                prices=out_path['totalPriceWithDecimal']['price']
                name=out_path['allFareBrandNames'][0]
                outbound_route.append(new_origin)
                if stop!=0:
                    for route in out_path['slices'][0]['layoverInfo']:
                        out_code=route['airport']['code']
                        outbound_route.append(out_code)
                outbound_route.append(new_des)
                out_route = ",".join(outbound_route)

                for i in out_path['proposalComponents']:
                    if i["type"] == "FLY":     
                        f_item_key = i['itemKey']
                        f_price_key = i['priceKey']
                        f_type = i['type']
                        f_index = i['componentIndex']
                        fly_component = i['componentKey']
                    else:
                        d_item_key = i['itemKey']
                        d_price_key = i['priceKey']
                        d_type = i['type']
                        d_index = i['componentIndex']
                        drive_component = i['componentKey']

                for l in out_path['slices'][0]['segments'] :   
                    outbound_market=l['marketingAirline']
                    marketing_airlines.append(outbound_market)
                    flight_number.append(outbound_market+l['flightNumber'])

                    depart_dt=l['departInfo']['time']['dateTime']
                    ar_dt=datetime.fromisoformat(depart_dt)
                    outbound_depart_date=ar_dt.date()
                    print(outbound_depart_date)
                    outbound_depart_time=str(ar_dt.time())[:5]

                    dept_code=l['departInfo']['airport']['code']
                    dept_date=l['departInfo']['time']['dateTime']
                    de_dt=datetime.fromisoformat(dept_date)
                    start_date=de_dt.date()
                    de_time=de_dt.time()
                    arrival_code=l['arrivalInfo']["airport"]['code']
                    arrival_names=l['arrivalInfo']['airport']['name']
                    arrival_name = arrival_names.replace(" ", "+")
                    arrival_date=l['arrivalInfo']['time']['displayDate']
                    arrival_data=l['arrivalInfo']['time']['dateTime']
                    ft_dept=datetime.fromisoformat(arrival_data)
                    out_arrival_formatted=ft_dept.strftime("%Y%m%d-%H:%M") 
                    ar_dt=datetime.fromisoformat(dept_date)
                    end_date=ar_dt.date()
                    ar_time=ar_dt.time()
                    
                out_market=",".join(marketing_airlines)
                out_flight_num = ",".join(flight_number)
                fetch_inbound_flights,se = self.load_inboundfl(se,new_cguid,request_id,session_key,dept_code,arrival_code,start_date,end_date,f_index,fly_component,slice_keys,name,prices,stop,adults)
                datas=json.loads(fetch_inbound_flights)

                total_cost=99999999999
                in_path = ''
                for min_price_in in datas['data']['airSearchResp']['listings']:
                    if min_price_in["totalPriceWithDecimal"]['price']<total_cost:
                        total_cost=min_price_in["totalPriceWithDecimal"]['price']
                        in_path = min_price_in
                    else:
                        continue


                inbound_route=[]
                inbound_market=[]
                in_flight_number=[]
                in_stop=in_path['slices'][0]['stops']
                in_bound_duration=in_path['slices'][0]['durationInMinutes']
                in_hrs=int(in_bound_duration)//60
                in_mins=int(out_bound_duration)%60
                in_flight_duration=f'{in_hrs:02d}:{in_mins:02d}'


                totalcost = float(in_path['totalPriceWithDecimal']['price'])
                new_prices=in_path['price'][0]['amount']
                avg_price=in_path['price'][1]['amount']
                #   print(avg_price)
                inbound_route.append(new_des)
                if stop!=0:
                    for route in in_path['slices'][0]['layoverInfo']:
                        in_code=route['airport']['code']
                        inbound_route.append(in_code)
                inbound_route.append(new_origin)
                in_route = ",".join(inbound_route)
                new_name=in_path['allFareBrandNames'][0]
                for l in in_path['slices'][0]['segments'] : 
                    inbound_marketing=l['marketingAirline']
                    inbound_market.append(inbound_marketing)
                    in_flight_number.append(inbound_marketing+l['flightNumber'])   
                    dept_dt=l['departInfo']['time']['dateTime']
                    info_dt=datetime.fromisoformat(dept_dt)
                    inbound_depart_date=info_dt.date()
                    inbound_depart_time=str(info_dt.time())[:5]
                    ft=datetime.fromisoformat(dept_dt)
                    dept_formatted=ft.strftime("%Y%m%d-%H:%M")
                    print(dept_formatted)
                    # in_dept_date,in_dept_time=
                    # print(dept_formatted)
                    arr_dt=l['arrivalInfo']['time']['dateTime']
                    arr_date=l['arrivalInfo']['time']['displayDate']
                    
                in_flight_num = ",".join(in_flight_number)
                in_market=",".join(inbound_market)
                components=[
                        {"index": f_index,
                        "type": f_type, 
                        "key": fly_component, 
                        "itemKey": f_item_key, 
                        "priceKey": f_price_key,
                        "flyAncillary":{"bags":[]}
                        },
                        {"index": d_index, 
                        "type": d_type, 
                        "key": drive_component, 
                        "itemKey": d_item_key, 
                        "priceKey": d_price_key}
                ]
                encoded = urllib.parse.urlencode({
                            "components": json.dumps(components),
                })

                components = [
                        {
                        "index": f_index,
                        "type": f_type,
                        "key": fly_component,
                        "itemKey": f_item_key,
                        "priceKey": f_price_key
                        },
                        {
                        "index": d_index, 
                        "type": d_type, 
                        "key": drive_component, 
                        "itemKey": d_item_key, 
                        "priceKey": d_price_key
                        }
                    ]

                data1 = {
                "components": components,
                "cartKey": new_cart,
                "pivotKey": fly_component,
                "uspCacheKey": new_cache ,
                "basketKey": "",
                "totalCost": prices
                }

                encoded = urllib.parse.urlencode({
                "components": json.dumps(data1["components"]),
                "cartKey": data1["cartKey"],
                "pivotKey": data1["pivotKey"],
                "uspCacheKey": data1["uspCacheKey"],
                "basketKey": data1["basketKey"],
                "totalCost": data1["totalCost"]
                })

                fetch_car_dynamic,se = self.load_car_dynamic(se,encoded,adults)
                data=json.loads(fetch_car_dynamic)

                new_pkgDet=data['search']['params']['pkgDetails'][0]
                fetch_cars,se = self.load_cars(se,new_cguid,drive_component,new_prices,avg_price,arrival_code,out_arrival_formatted,dept_formatted,adults,currency,pos)
                datas=json.loads(fetch_cars)



                for items in datas['data']['uspSearch']['vehicles']:
                    car_type = items['name']
                    car_rental = items['partner']['name']
                    bag_capacity = items['vehicleFeatures']['bagCapacity']
                    people_capacity = items['vehicleFeatures']['peopleCapacity']
                    AC = items['vehicleFeatures']['isAC']
                    transmission = items['vehicleFeatures']['transmission']
                    AC_text = "AC" if AC else "NO AC"
                    car_model = items['example']
                    car_model = f"{car_model},BAGS:{bag_capacity},PASSENGERS:{people_capacity},TRANSMISSION:{transmission},AC:{AC_text}"
                    total_cost_with_taxes=items['packagePriceFromUsp']['totalCost']
                    

                    Final.append({
                    "refid":refid,
                    "comp_source":comp_source,
                    "comp_region":comp_region,
                    "comp_area":comp_area,
                    "comp_destination":destination,
                    "comp_origin":origin,
                    "comp_passenger_count":adults,
                    "comp_number_of_rooms":None,
                    "comp_hotel_id":None,
                    "comp_hotel_name":None,
                    "comp_customer_observation_date":observation_date,
                    "comp_customer_observation_time":observation_time,
                    "comp_outbound_departure_date":str(outbound_depart_date),
                    "comp_outbound_departure_time":outbound_depart_time,
                    "comp_inbound_departure_date":str(inbound_depart_date),
                    "comp_inbound_departure_time":inbound_depart_time,
                    "comp_hotel_check_in_date":None,
                    "comp_hotel_check_out_date":None,
                    "comp_hotel_room_type":None,
                    "comp_hotel_chain":None,
                    "comp_total_without_local_taxes_and_fees":None,
                    "comp_total_with_local_taxes_and_fees":total_cost_with_taxes,
                    "comp_outbound_route":out_route,
                    "comp_outbound_marketing_carrier_list":out_market,
                    "comp_outbound_flight_number":out_flight_num,
                    "comp_outbound_booking_class":None,
                    "comp_inbound_route":in_route,
                    "comp_inbound_marketing_carrier_list":in_market,
                    "comp_inbound_flight_number":in_flight_num,
                    "comp_inbound_booking_class":None,
                    "comp_outbound_flight_duration":out_flight_duration,
                    "comp_inbound_flight_duration":in_flight_duration,
                    "comp_overnight_flight_indicator":None,
                    # "comp_outbound_time_band":None,
                    # "comp_inbound_time_band":None,
                    "comp_outbound_num_stops":stop,
                    "comp_inbound_num_stops":in_stop,
                    # "comp_long_carrier_type":None,
                    "comp_car_rental_company":car_rental,
                    "comp_car_type":car_type,
                    "comp_car_model":car_model,
                    "comp_hotel_inventory_category": None,
                    "comp_hotel_refundable_category":None,
                    "comp_refundable_rate": None,
                    })
        if Final:
            with open("final_fcdata","w",encoding="utf-8") as f:
                f.write(str(Final))
            

if __name__ == "__main__":
    obj = Booking()
    obj.main([[1,"20251129","20251202",2,"USD","US","MEX","LAX"]])