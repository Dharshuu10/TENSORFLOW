from audio import download_audio,convert_audio_to_text
import time,random,os,subprocess,socket,pychrome,pyautogui,json,shutil,string,psutil,platform,tempfile,re,urllib.request
from datetime import datetime


def get_random_port():
    while True:
        port = random.randint(1000, 35000)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            result = sock.connect_ex(('127.0.0.1', port))
            if result != 0:
                return port
            

def random_sleep(min,max):
    time.sleep(random.uniform(min,max))


def is_chrome_running():
    for proc in psutil.process_iter(attrs=['pid', 'name']):
        if 'chrome' in proc.info['name'].lower():
            return True
    return False


def kill_chrome():
    if platform.system() == "Windows":
        os.system('taskkill /im chrome.exe /f >nul 2>&1')
    else:
        os.system('pkill -9 chrome')


def generate_random_profile_name():
    return ''.join(random.choices(string.ascii_lowercase, k=8))


def delete_profile_dir(profile_dir):
    retry_attempts = 3
    for attempt in range(retry_attempts):
        try:
            shutil.rmtree(profile_dir)
            return True
        except Exception as e:
            print(f"Attempt {attempt + 1}/{retry_attempts} failed to delete profile: {e}")
            if attempt < retry_attempts - 1:
                time.sleep(3)
    return False


def human_type(text):
    for ch in text:
        subprocess.run(["xdotool", "keydown", ch])
        time.sleep(random.uniform(0.03, 0.07))
        subprocess.run(["xdotool", "keyup", ch])
        time.sleep(random.uniform(0.08, 0.18))


def driver_load(proxy, domain_url):
    browser = None
    profilename = None
    global rseed

    try:
        if '@' in str(proxy):
            credentials, host_port = proxy.split('@')
            proxy_user, proxy_pass = credentials.split(':')
            proxy_host_port = f'http://{host_port}'
        else:
            proxy_host_port = proxy
            proxy_user = ''

        profilename = random.choice(['profile2', 'profile3', 'profile4'])
        os_username = os.popen("whoami").read().strip().split('\\')[-1]

        temp_dir = tempfile.mkdtemp()

        if os.name == 'nt':
            browser_name = "start chrome"
            dir_path = temp_dir
        else:
            browser_name = "google-chrome"
            dir_path = temp_dir

        profile_dir = os.path.join(dir_path, profilename)

        new_port = get_random_port()

        options = [
            f'--proxy-server={proxy_host_port}',
            f'--user-data-dir={dir_path}',
            f'--profile-directory={profilename}',
            f'--remote-debugging-port={new_port}',
            '--start-maximized',
            '--incognito',
            '--log-level=3',
            '--no-first-run', 
            '--disable-extensions', 
            '--disable-gpu'
        ]

        subprocess.Popen([browser_name] + options)
        time.sleep(4)

        if is_chrome_running():
            browser = pychrome.Browser(url=f'http://localhost:{new_port}')
            tabs = browser.list_tab()
            tab = tabs[0]
            tab.start()
            tab.Network.enable()
            tab.DOM.enable()
            tab.Page.enable()
            tab.Runtime.enable()

            version_info = json.load(
                urllib.request.urlopen(f"http://localhost:{new_port}/json/version")
            )

            browser_ws = version_info["webSocketDebuggerUrl"]

            print("🔗 Browser WS endpoint:", browser_ws)

            result = subprocess.Popen(
                ["node", "capture.js", browser_ws],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1
            )
            
            tab.Page.navigate(url=domain_url)
            
            if proxy_user:
                time.sleep(1.5)
                screenWidth, screenHeight = pyautogui.size()
                centerX, centerY = screenWidth // 2, screenHeight // 2
                pyautogui.moveTo(centerX, centerY)
                time.sleep(1.5)
                pyautogui.click()
                pyautogui.click()
                pyautogui.write(proxy_user)
                pyautogui.press('tab')
                pyautogui.write(proxy_pass) 
                time.sleep(3)
                pyautogui.press('enter')
            
            time.sleep(30)

            for line in result.stdout:
                line = line.strip()
                print("[NODE]", line)

                if line == "READY":
                    print("🟢 Node listener ready")

                if line == "CAPTCHA_DONE":
                    print("🟡 Captcha detected — triggering solve")
            
                    audio_data = open('captcha_response_.html','r').read()

                    audio_path = re.search(r"captchaAudioChallengePath:\s*'(.*?)'",str(audio_data)).group(1).strip()
                    print('audio_path---------------------------------------',audio_path)

                    audio_file = download_audio(audio_path)
                    audio_text = convert_audio_to_text(audio_file)
                    numbers_string = re.sub(r'\D', '', audio_text)
                    print(numbers_string)

                    for i in range(3):
                        subprocess.run(["xdotool", "key", "Tab"])
                    time.sleep(2)
                    subprocess.run(["xdotool", "key", "Return"])

                    time.sleep(2)

                    for i in range(2):
                        subprocess.run(["xdotool", "key", "Tab"])
                    time.sleep(3)
                    
                    subprocess.run(["xdotool", "key", "Return"])

                    time.sleep(10)
                    print(pyautogui.position())
                    x = 278
                    y = 463

                    for i in range(0,len(numbers_string)):
                        subprocess.run([
                            "xdotool",
                            "mousemove", str(x), str(y),
                            "click", "1"
                        ])
                        random_sleep(0.2,0.5)
                        human_type(str(numbers_string[i]))
                        random_sleep(3,5)
                        x += 47

                    time.sleep(random.uniform(2,3)) 

                    subprocess.run(["xdotool", "key", "Tab"])
                    time.sleep(random.uniform(0.2, 0.6))

                    subprocess.run(["xdotool", "key", "Return"])
                    subprocess.run(["xdotool", "key", "Return"])
                
                if line == "DOME_DONE":
                    print("Dome captured — finishing")
                    break

            time.sleep(15)
            
            tab.stop()
            browser.close_tab(tab)

    except Exception as e:
        print("Error:", e)

    if profilename and os.path.exists(profile_dir):
        if delete_profile_dir(profile_dir):
            print(f"Profile {profilename} deleted successfully.")

        else:
            print(f"Failed to delete profile {profilename} after retries.")

if __name__ == "__main__":
    domain_url = 'https://shop.holasunholidays.ca/'
    proxy = 'aiatproxies:YQI2HQ4-DZXEP1K-LU1ZOVX-CVKZDJL-VM4JG47-GGJHXII-YPO8XYJ@private.residential.proxyrack.net:10042'
    captcha_image = driver_load(proxy, domain_url)