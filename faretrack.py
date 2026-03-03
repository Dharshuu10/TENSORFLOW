from seleniumwire import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from datetime import datetime,timedelta
import random,time,gzip,brotli,zlib,sys,re,json,uuid,socket,shutil,os,tempfile,pychrome
import time
from threading import Event

def decode_response(req):
    body = req.response.body
    headers = req.response.headers or {}

    encoding = headers.get('Content-Encoding', '').lower()

    try:
        if 'gzip' in encoding:
            body = gzip.decompress(body)

        elif 'br' in encoding:
            body = brotli.decompress(body)

        elif 'deflate' in encoding:
            body = zlib.decompress(body)

        return body.decode('utf-8', errors='ignore')

    except Exception as e:
        print("Decode failed:", e)
        return body.decode('utf-8', errors='ignore')

def get_random_port():
        while True:
            port = random.randint(1000, 35000)
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                result = sock.connect_ex(('127.0.0.1', port))
                if result != 0:
                    return port


class ProxyExtension:
        manifest_json = """
        {
            "version": "1.0.0",
            "manifest_version": 2,
            "name": "Chrome Proxy",
            "permissions": [
                "proxy",
                "tabs",
                "unlimitedStorage",
                "storage",
                "<all_urls>",
                "webRequest",
                "webRequestBlocking"
            ],
            "background": {"scripts": ["background.js"]},
            "minimum_chrome_version": "76.0.0"
        }
        """
        background_js = """
        var config = {
            mode: "fixed_servers",
            rules: {
                singleProxy: {
                    scheme: "http",
                    host: "%s",
                    port: %d
                },
                bypassList: ["localhost"]
            }
        };

        chrome.proxy.settings.set({value: config, scope: "regular"}, function() {});

        function callbackFn(details) {
            return {
                authCredentials: {
                    username: "%s",
                    password: "%s"
                }
            };
        }

        chrome.webRequest.onAuthRequired.addListener(
            callbackFn,
            { urls: ["<all_urls>"] },
            ['blocking']
        );
        """

        def __init__(self, host, port, user, password):
            self._dir = os.path.normpath(tempfile.mkdtemp())
            manifest_file = os.path.join(self._dir, "manifest.json")
            with open(manifest_file, mode="w") as f:
                f.write(self.manifest_json)
            background_js = self.background_js % (host, port, user, password)
            background_file = os.path.join(self._dir, "background.js")
            with open(background_file, mode="w") as f:
                f.write(background_js)

        @property
        def directory(self):
            return self._dir

        def __del__(self):
            shutil.rmtree(self._dir)

def fetch_response(url_to_get,response_url_token,proxy):
    global received_response
    def getRandomPort():
        """Generate a random port number."""
        return random.randint(1000, 35000)

    def init_profile(profilename,browser_name,dir_path,proxy):

        if os.name == 'nt':
            os.system('taskkill /im chrome.exe /f')
        else:
            os.system('killall -9 chrome')

        random_key = getRandomPort()

        if proxy:
            if type(proxy) != str:
                try:
                    proxy = proxy["https"]
                except:
                    proxy = proxy["http"]
                proxies = re.sub("https://|http://", "", proxy)
            else:
                proxies = proxy
        else:
            proxies = proxy

        if proxies:
            if '@' in proxies:
                PROXY_HOST_PROXY_PORT = proxies[(proxies.index('@') + 1):]
                PROXY_HOST = PROXY_HOST_PROXY_PORT[0:(
                    PROXY_HOST_PROXY_PORT.index(':'))]
                PROXY_PORT = int(PROXY_HOST_PROXY_PORT[(
                    PROXY_HOST_PROXY_PORT.index(':') + 1):])
                PROXY_USER = proxies[0:proxies.index(':')]
                PROXY_PASS = proxies[(proxies.index(':') + 1):(proxies.index('@'))]
                proxy123 = (PROXY_HOST, PROXY_PORT, PROXY_USER, PROXY_PASS)
                proxy_extension = ProxyExtension(*proxy123)
                proxy_path = proxy_extension.directory
                os.system(
                f'''{browser_name} --remote-allow-origins=* --no-first-run --user-data-dir={dir_path} --headless=new --profile-directory={profilename} --remote-debugging-port={random_key} --load-extension="{proxy_path}"  &''')#--headless &''')
            else:
                os.system(
                f'''{browser_name} --remote-allow-origins=* --no-first-run --proxy-server={proxies} --headless=new --user-data-dir={dir_path} --profile-directory={profilename} --remote-debugging-port={random_key} &''')#--headless &''')
        else:
            os.system(
            f'''{browser_name} --remote-allow-origins=* --no-first-run --user-data-dir={dir_path} --headless=new --profile-directory={profilename} --remote-debugging-port={random_key} &''')#--headless &''')

        time.sleep(15)

    def fetch_responses(profilename,browser_name,dir_path,url,proxy):

        if os.name == 'nt':
            os.system('taskkill /im chrome.exe /f')
        else:
            os.system('killall -9 chrome')

        random_key = getRandomPort()

        if proxy:
            if type(proxy) != str:
                try:
                    proxy = proxy["https"]
                except:
                    proxy = proxy["http"]
                proxies = re.sub("https://|http://", "", proxy)
            else:
                proxies = proxy
        else:
            proxies = proxy

        if proxies:
            if '@' in proxies:
                PROXY_HOST_PROXY_PORT = proxies[(proxies.index('@') + 1):]
                PROXY_HOST = PROXY_HOST_PROXY_PORT[0:(
                    PROXY_HOST_PROXY_PORT.index(':'))]
                PROXY_PORT = int(PROXY_HOST_PROXY_PORT[(
                    PROXY_HOST_PROXY_PORT.index(':') + 1):])
                PROXY_USER = proxies[0:proxies.index(':')]
                PROXY_PASS = proxies[(proxies.index(':') + 1):(proxies.index('@'))]
                proxy123 = (PROXY_HOST, PROXY_PORT, PROXY_USER, PROXY_PASS)
                proxy_extension = ProxyExtension(*proxy123)
                proxy_path = proxy_extension.directory
                os.system(
                f'''{browser_name} --remote-allow-origins=* --no-first-run --user-data-dir={dir_path} --profile-directory={profilename} --headless=new --incognito --remote-debugging-port={random_key} --load-extension="{proxy_path}" &''')
            else:
                os.system(
                f'''{browser_name} --remote-allow-origins=* --no-first-run --proxy-server={proxies} --user-data-dir={dir_path} --profile-directory={profilename} --headless=new --incognito --remote-debugging-port={random_key} &''')
        else:
            os.system(
            f'''{browser_name} --remote-allow-origins=* --no-first-run --headless=new --user-data-dir={dir_path} --profile-directory={profilename} --remote-debugging-port={random_key} &''')

        time.sleep(1)
        browser = pychrome.Browser(url=f"http://localhost:{random_key}")
        tabs = browser.list_tab()
        tab = tabs[0]
        tab.start()

        tab.Network.enable()
        received_response = None  

        def response_received(**kwargs):
            nonlocal received_response

            request_id = kwargs.get("requestId")
            response = kwargs.get("response")

            if not response:
                return

            response_url = response.get("url")

            if response_url_token in response_url:
                print(f"Keyword found in URL: {response_url}")
                time.sleep(2)

                response_body = tab.Network.getResponseBody(requestId=request_id)
                pagedata = response_body["body"]

                if '<!doctype' not in pagedata:
                    print("Flighttix response found")
                    received_response = str(pagedata)
                else:
                    print("Invalid Response")

        # received_response = response_received
        tab.Network.responseReceived = response_received
        tab.Page.navigate(url=url, _timeout=35)
        time.sleep(random.randint(30,35))

        browser.close_tab(tab)
        tab.stop()
        return received_response


    os_username = os.popen("whoami").read().strip()
    if '\\' in os_username:
        os_username = os_username.split('\\')[-1]
    if os.name == 'nt':
        browser_name = "start chrome"
        dir_path = f"""C:\\Users\\{os_username}\\AppData\\Local\\Google\\Chrome\\User Data\\"""
    else:
        browser_name = "google-chrome"
        dir_path = f"/home/{os_username}/.config/google-chrome/"
    profilename = f"profile_{uuid.uuid4().hex}"
    profilepath = os.path.join(dir_path, profilename)
    os.makedirs(profilepath)
    init_profile(profilename,browser_name,profilepath,proxy)
    url_to_fetch = url_to_get
    try:
        response = fetch_responses(profilename,browser_name,profilepath,url_to_fetch,proxy)
        if response:
            return response 
        else:
            return None
    finally:
        if os.path.exists(profilepath):
            if os.name == 'nt':
                os.system('taskkill /im chrome.exe /f')
            else:
                os.system('killall -9 chrome')
            shutil.rmtree(profilepath)
            print(f"Deleted profile directory: {profilepath}")
        

def driver_load(flyfrom,flyto,proxy,route_type,departdate,returndate,adults,cabin):
    if route_type == 2:
        URL = f"https://flighttix.de/flights/search?adults={adults}&children=0&infants=0&cabinClass={cabin}&bounds[0][departureCode]={flyfrom}&bounds[0][destinationCode]={flyto}&bounds[0][departureDate]={departdate}&bounds[1][departureCode]={flyto}&bounds[1][destinationCode]={flyfrom}&bounds[1][departureDate]={returndate}&searchId="
    else:
        URL = f"https://flighttix.de/flights/search?adults={adults}&children=0&infants=0&cabinClass={cabin}&bounds[0][departureCode]={flyfrom}&bounds[0][destinationCode]={flyto}&bounds[0][departureDate]={departdate}"

    response = fetch_response(URL,'search?adult',proxy)
    return response
    
def extraction(response,route_type,cabin):
    global outbound_ls,inbound_ls,details,json_data
    try:
        dtcollected = datetime.today().strftime("%Y-%m-%d")
        if not response:
            status_code=2
            jdata={"refid":refid,"flyfrom":flyfrom,"flyto":flyto,"routetype":route_type,"departdate":departdate,"returndate":returndate,"los":los,"travellers":travelers,"source":source,"pos":pos,"price":"","currency":"","ratedescription":"","facilities":"","details":"","totaldistance":"","dtcollected":str(dtcollected),"status_code":status_code,"cabinclass":cabin}    
            json_data.append(jdata)
            return json.dumps(json_data)
        
        out_data = json.loads(response)
        print(out_data.keys())
        json_data = [];details = [];outbound_ls = [];inbound_ls = []
        if 'results' not in out_data.keys():
            status_code=2
            jdata={"refid":refid,"flyfrom":flyfrom,"flyto":flyto,"routetype":route_type,"departdate":departdate,"returndate":returndate,"los":los,"travellers":travelers,"source":source,"pos":pos,"price":"","currency":"","ratedescription":"","facilities":"","details":"","totaldistance":"","dtcollected":str(dtcollected),"status_code":status_code,"cabinclass":cabin}    
            json_data.append(jdata)
            return json.dumps(json_data)
        else:
            if route_type == 1:
                fly_position = 0
                for outbound_listing in out_data['results']:
                    outbound_dict = outbound_listing
                    fly_position += 1
                    for bounds in outbound_dict['bounds']:
                        stopls = [];flighttime_ls = [];multipleairline_ls = [];aircraftchange_ls = []
                        for segs in bounds['segments']:
                            dep_date,dep_time = segs['departureDateTime'].split('T')
                            dep_time = dep_time[:5]
                            arrv_date,arrv_time = segs['arrivalDateTime'].split('T')
                            arrv_time = arrv_time[:5]
                            depart_loc = segs['departureAirport']['code']
                            arrv_loc = segs['destinationAirport']['code']
                            FlightNumber = segs['flightNumber']
                            waittime = '00:00'
                            if 'transferData' in segs.keys():
                                waittime_hrs = int(re.search(r'(\d+)',segs['transferData']['duration']).group(1)) // 3600
                                waitime_mins = int(re.search(r'(\d+)',segs['transferData']['duration']).group(1)) // 60
                                waitime_mins = waitime_mins % 60 
                                waittime = f'{int(waittime_hrs):02d}:{int(waitime_mins):02d}'

                            Airlinecode = segs['airline']['code']
                            multipleairline_ls.append(Airlinecode)
                            AirlineName = segs['airline']['name']
                            operatedby = segs['operatingAirline']['code']
                            departure_dt = datetime.strptime(dep_date + " " + dep_time,"%Y-%m-%d %H:%M")
                            arrival_dt = datetime.strptime(arrv_date + " " + arrv_time,"%Y-%m-%d %H:%M")
                            flight_time = arrival_dt - departure_dt
                            flighttime_ls.append(flight_time)
                            flight_time_hrs,flight_time_mins,flight_time_secs = str(flight_time).split(":")
                            flight_time = f'{int(flight_time_hrs):02}:{int(flight_time_mins):02d}'
                            image_url = f'https://cdn.flighttix.de/images/airlines/V2/wide/{Airlinecode}.png'
                            facilities = {
                                "faretype": None,
                                "carryonbaggage": {
                                    "General": None,
                                    "1xfree_bag": None,
                                    "2xfree_bag": None,
                                    "3xfree_bag": None,
                                },
                                "checkedbaggage": {
                                    "General": None,
                                    "1st_checkedbag": None,
                                    "2nd_checkedbag": None,
                                    "prioritybaggage": None,
                                },
                                "miles": {
                                    "50%_miles": None,
                                    "100%_miles": None,
                                    "150%_miles": None,
                                    "200%_miles": None,
                                    "miles_earned": None,
                                },
                                "snacks": None,
                                "meals": None,
                                "alcoholicdrinks": None,
                                "wifi": None,
                                "loungeaccess": None,
                                "can'cellation": None,
                                "changes": None,
                                "seatchoice": None,
                                "prioritycheckin": None,
                                "prioritysecurity": None,
                                "premiumseating": None,
                                "priorityboarding": None,
                            }
                            STOP = {
                                "origin": depart_loc,
                                "destination": arrv_loc,
                                "description": None,
                                "departuredate": dep_date,
                                "departuretime": dep_time[:5],
                                "arrivaldate": arrv_date,
                                "arrivaltime": arrv_time[:5],
                                "airline": Airlinecode,
                                "flightnumber": FlightNumber,
                                "flighttime": flight_time,
                                "waittime": waittime,
                                "facilities": facilities,
                                "airlinename": AirlineName,
                                "aircraft": None,
                                "distance": None,
                                "operatedby": operatedby,
                                "image_url":image_url,

                            }
                            stopls.append(STOP)
                        # duration_hrs = int(re.search(r'(\d+)',bounds['totalFlightDuration']).group(1)) // 3600 
                        # duration_mins = int(re.search(r'(\d+)',bounds['totalFlightDuration']).group(1)) // 60
                        # duration_mins = duration_mins % 60
                        # duration = f'{int(duration_hrs):02d}:{int(duration_mins):02d}:00' 
                        # # total_duration = datetime.strptime(total_duration,"%H:%M:%S")
                        # hours, minutes, seconds = map(int, duration.split(":"))

                        # total_duration = timedelta(
                        #     hours=hours,
                        #     minutes=minutes,
                        #     seconds=seconds
                        # )

                        # Multipleairline = 1 if len(list(set(multipleairline_ls))) > 1 else 0
                        # Aircraftchange = (1 if len(list(set(aircraftchange_ls))) > 1 else 0)
                        # nbrstops = len(stopls)-1
                        # total_price = outbound_dict['flightPricing']['adultPrice']['regularPrice']['amount']
                        # currency = outbound_dict['flightPricing']['adultPrice']['regularPrice']['currency']
                        # feesandothers = None
                        # baseprice = None
                        # ly = timedelta(0)
                        # for time in flighttime_ls:
                        #     ly += time 

                        # layover = '00:00'
                        # if ly:
                        #     layover = str(total_duration - ly)
                        #     layover_hrs,layover_mins,layover_secs = layover.split(":")
                        #     total_layover = f'{int(layover_hrs):02d}:{int(layover_mins):02d}'
                        total_seconds = int(re.search(r'(\d+)', bounds['totalFlightDuration']).group(1))
                        duration_hours = total_seconds // 3600
                        duration_minutes = (total_seconds % 3600) // 60
                        duration_seconds = total_seconds % 60

                        total_duration = timedelta(
                            hours=duration_hours,
                            minutes=duration_minutes,
                            seconds=duration_seconds
                        )
                        Multipleairline = 1 if len(set(multipleairline_ls)) > 1 else 0
                        Aircraftchange = 1 if len(set(aircraftchange_ls)) > 1 else 0
                        nbrstops = len(stopls) - 1

                        total_price = outbound_dict['flightPricing']['adultPrice']['regularPrice']['amount']
                        currency = outbound_dict['flightPricing']['adultPrice']['regularPrice']['currency']
                        feesandothers = None  
                        baseprice = None      

                        ly = sum(flighttime_ls, timedelta(0))

                        layover_td = total_duration - ly

                        if layover_td.total_seconds() < 0:
                            layover_td = timedelta(0)

                        layover_total_seconds = int(layover_td.total_seconds())
                        layover_hours = layover_total_seconds // 3600
                        layover_minutes = (layover_total_seconds % 3600) // 60

                        total_layover = f"{layover_hours:02d}:{layover_minutes:02d}"
                        
                        status_code = 200 if total_price else 201
                        taxstatus = 1 if total_price else None
                        outbound_ls.append({
                            "multipleairline": Multipleairline,
                            "layover": total_layover,
                            "basefare": baseprice,
                            "aircraftchange": Aircraftchange,
                            "price": total_price,
                            "priceclass": "STANDARD",
                            "currency": currency,
                            "feesandothers": feesandothers,
                            "description": None,
                            "numofstops": nbrstops,
                            "stop": stopls,
                            "flight_statuscode": status_code,
                            "taxstatus": taxstatus,
                            "flight_position":fly_position
                        })

                
                    # open("/home/ai/Programs/faretrack/vliegtickets/outbound_extracted","w").write(json.dumps(details)) 
                
                    
            else:
                fly_position = 0
                for outbound_listing in out_data['results']:
                    outbound_dict = outbound_listing
                    fly_position += 1
                    for id,bounds in enumerate(outbound_dict['bounds']):
                        stopls = [];flighttime_ls = [];multipleairline_ls = [];aircraftchange_ls = []
                        for segs in bounds['segments']:
                            dep_date,dep_time = segs['departureDateTime'].split('T')
                            dep_time = dep_time[:5]
                            arrv_date,arrv_time = segs['arrivalDateTime'].split('T')
                            arrv_time = arrv_time[:5]
                            depart_loc = segs['departureAirport']['code']
                            arrv_loc = segs['destinationAirport']['code']
                            FlightNumber = segs['flightNumber']
                            waittime = '00:00'
                            if 'transferData' in segs.keys():
                                waittime_hrs = int(re.search(r'(\d+)',segs['transferData']['duration']).group(1)) // 3600
                                waitime_mins = int(re.search(r'(\d+)',segs['transferData']['duration']).group(1)) // 60
                                waitime_mins = waitime_mins % 60 
                                waittime = f'{int(waittime_hrs):02d}:{int(waitime_mins):02d}'

                            Airlinecode = segs['airline']['code']
                            multipleairline_ls.append(Airlinecode)
                            AirlineName = segs['airline']['name']
                            operatedby = segs['operatingAirline']['code']
                            departure_dt = datetime.strptime(dep_date + " " + dep_time,"%Y-%m-%d %H:%M")
                            arrival_dt = datetime.strptime(arrv_date + " " + arrv_time,"%Y-%m-%d %H:%M")
                            flight_time = arrival_dt - departure_dt
                            flighttime_ls.append(flight_time)
                            flight_time_hrs,flight_time_mins,flight_time_secs = str(flight_time).split(":")
                            flight_time = f'{int(flight_time_hrs):02}:{int(flight_time_mins):02d}'
                            image_url = f'https://cdn.flighttix.de/images/airlines/V2/wide/{Airlinecode}.png'
                            facilities = {
                                "faretype": None,
                                "carryonbaggage": {
                                    "General": None,
                                    "1xfree_bag": None,
                                    "2xfree_bag": None,
                                    "3xfree_bag": None,
                                },
                                "checkedbaggage": {
                                    "General": None,
                                    "1st_checkedbag": None,
                                    "2nd_checkedbag": None,
                                    "prioritybaggage": None,
                                },
                                "miles": {
                                    "50%_miles": None,
                                    "100%_miles": None,
                                    "150%_miles": None,
                                    "200%_miles": None,
                                    "miles_earned": None,
                                },
                                "snacks": None,
                                "meals": None,
                                "alcoholicdrinks": None,
                                "wifi": None,
                                "loungeaccess": None,
                                "can'cellation": None,
                                "changes": None,
                                "seatchoice": None,
                                "prioritycheckin": None,
                                "prioritysecurity": None,
                                "premiumseating": None,
                                "priorityboarding": None,
                            }
                            STOP = {
                                "origin": depart_loc,
                                "destination": arrv_loc,
                                "description": None,
                                "departuredate": dep_date,
                                "departuretime": dep_time[:5],
                                "arrivaldate": arrv_date,
                                "arrivaltime": arrv_time[:5],
                                "airline": Airlinecode,
                                "flightnumber": FlightNumber,
                                "flighttime": flight_time,
                                "waittime": waittime,
                                "facilities": facilities,
                                "airlinename": AirlineName,
                                "aircraft": None,
                                "distance": None,
                                "operatedby": operatedby,
                                "image_url":image_url,

                            }
                            stopls.append(STOP)
                        
                        priceclass_ = bounds['cabinClassCode']
                        duration_hrs = int(re.search(r'(\d+)',bounds['totalFlightDuration']).group(1)) // 3600 
                        duration_mins = int(re.search(r'(\d+)',bounds['totalFlightDuration']).group(1)) // 60
                        duration_mins = duration_mins % 60
                        duration = f'{int(duration_hrs):02d}:{int(duration_mins):02d}:00' 
                        # total_duration = datetime.strptime(total_duration,"%H:%M:%S")
                        hours, minutes, seconds = map(int, duration.split(":"))

                        total_duration = timedelta(
                            hours=hours,
                            minutes=minutes,
                            seconds=seconds
                        )

                        Multipleairline = 1 if len(list(set(multipleairline_ls))) > 1 else 0
                        Aircraftchange = (1 if len(list(set(aircraftchange_ls))) > 1 else 0)
                        nbrstops = len(stopls)-1
                        total_price = outbound_dict['flightPricing']['adultPrice']['regularPrice']['amount']
                        currency = outbound_dict['flightPricing']['adultPrice']['regularPrice']['currency']
                        feesandothers = None
                        baseprice = None
                        ly = timedelta(0)
                        for time in flighttime_ls:
                            ly += time 

                        layover = '00:00'
                        if ly:
                            layover = str(total_duration - ly)
                            layover_hrs,layover_mins,layover_secs = layover.split(":")
                            total_layover = f'{int(layover_hrs):02d}:{int(layover_mins):02d}'
                        
                        
                        status_code = 200 if total_price else 201
                        taxstatus = 1 if total_price else None
                        if id == 0:
                            outbound_ls.append({
                                "multipleairline": Multipleairline,
                                "layover": total_layover,
                                "basefare": baseprice,
                                "aircraftchange": Aircraftchange,
                                "price": total_price,
                                "priceclass": "STANDARD",
                                "currency": currency,
                                "feesandothers": feesandothers,
                                "description": None,
                                "numofstops": nbrstops,
                                "stop": stopls,
                                "flight_statuscode": status_code,
                                "taxstatus": taxstatus,
                                "flight_position":fly_position
                                
                            })
                        else:
                            inbound_ls.append({
                                "multipleairline": Multipleairline,
                                "layover": total_layover,
                                "basefare": baseprice,
                                "aircraftchange": Aircraftchange,
                                "price": None,
                                "priceclass": "STANDARD",
                                "currency": currency,
                                "feesandothers": feesandothers,
                                "description": None,
                                "numofstops": nbrstops,
                                "stop": stopls,
                                "flight_statuscode": status_code,
                                "taxstatus": taxstatus,
                                "flight_position":fly_position
                            })
                # open("/home/ai/Programs/faretrack/vliegtickets/roundtrip_extracted","w").write(json.dumps(jdata)) 
   
    except Exception as e:
        print('script error')
        status_code = 4
        _exc_type, _exc_value, exc_traceback = sys.exc_info()
        print ("*** tb_lineno:", exc_traceback.tb_lineno)
        except_errors=str(e)+"And Line number is:"+str(exc_traceback.tb_lineno)
        print (except_errors)


def flightrates(flyfrom,flyto,proxy,refid,route_type,departdate,returndate,travelers,priceclass,source,pos,los):
    try:
        dtcollected = datetime.today().strftime("%Y-%m-%d")
        if priceclass == 1:
            cabin = 'NO_PREFERENCE'
        elif priceclass == 2:
            cabin = 'BUSINESS'
        elif priceclass == 3:
            cabin = 'FIRST'
        else:
            cabin = 'PREMIUM_ECONOMY'
        
        adults = travelers['adults']
        try:
            response = driver_load(flyfrom,flyto,proxy,route_type,departdate,returndate,adults,cabin)

        except Exception as e:
            status_code = 5
            _exc_type, _exc_value, exc_traceback = sys.exc_info()
            print ("*** tb_lineno:", exc_traceback.tb_lineno)
            except_errors=str(e)+"And Line number is:"+str(exc_traceback.tb_lineno)
            print (except_errors)
            jdata = {"refid":refid,"flyfrom":flyfrom,"flyto":flyto,"routetype":route_type,"los":los,"departdate":str(departdate),"returndate":str(returndate),"travellers":travelers,"source":source,"pos":pos,"ratedescription":None,"details":None,"dtcollected":str(dtcollected),"cabinclass":priceclass,"status_code":status_code}
            return json.dumps([jdata])
        
        extract = extraction(response,route_type,cabin)

        if route_type == 1:
            if outbound_ls:
                for outbound in outbound_ls:
                    details.append({"outbound":outbound})
        else:
            if outbound_ls and inbound_ls:
                for outbound,inbound in zip(outbound_ls,inbound_ls):
                    details.append({"outbound":outbound,"inbound":inbound})
        
        if not details:
            status_code=2
            jdata={"refid":refid,"flyfrom":flyfrom,"flyto":flyto,"routetype":route_type,"departdate":departdate,"returndate":returndate,"los":los,"travellers":travelers,"source":source,"pos":pos,"price":"","currency":"","ratedescription":"","facilities":"","details":"","totaldistance":"","dtcollected":str(dtcollected),"status_code":status_code,"cabinclass":cabin}    
            json_data.append(jdata)
            return json.dumps(json_data)
        status_code = 0
        jdata={"refid":refid,"flyfrom":flyfrom,"flyto":flyto,"routetype":route_type,"departdate":departdate,"returndate":returndate,"los":los,"travellers":travelers,"source":source,"pos":pos,"ratedescription":None,"details":details,"dtcollected":str(dtcollected),"status_code":status_code,"cabinclass":priceclass}
        json_data.append(jdata)
        return json.dumps(json_data)
    
    except Exception as e:
        _exc_type, _exc_value, exc_traceback = sys.exc_info()
        except_errors=str(e)+"And Line number is:"+str(exc_traceback.tb_lineno)
        print (except_errors)



from support import supply
supply = supply()
proxyid = "28"
db, connect = supply.psql(2, "airfrance")
connect.execute(f"Select proxy from proxy_live where status in ({proxyid})")
resultset      = connect.fetchall()
proxy__        = supply.proxy_refreshed(resultset[random.randrange(0, len(resultset))][0])
print(proxy__)
departdate = '2026-02-25'
returndate = '2026-03-03'
flyfrom    = 'AMS'
flyto      = 'AGP'
route_type = 1
priceclass = 1
travelers  = {'adults':1,'infants':0}
proxy      = proxy__
los        = None
pos        = None
source     = ''
refid      = ''  
value = flightrates(flyfrom,flyto,proxy,refid,route_type,departdate,returndate,travelers,priceclass,source,pos,los)
with open('offline.html','w') as f:f.write(str(value))
try:print('Array Len',len(json.loads(value)[0]['details']))
except:print('Done')
