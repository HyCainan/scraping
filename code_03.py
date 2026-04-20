import time
 
class MyThread(threading.Thread)
    def __init__(self, url):
        threading.Thread.__init__(self)
        self.url = url


urls= [
    'https://tools-httpstatus.pickup-services.com/200',
    'https://tools-httpstatus.pickup-services.com/202',
    'https://tools-httpstatus.pickup-services.com/305',
    'https://tools-httpstatus.pickup-services.com/400',
    'https://tools-httpstatus.pickup-services.com/408',
    'https://tools-httpstatus.pickup-services.com/418',
    'https://tools-httpstatus.pickup-services.com/500',
    'https://tools-httpstatus.pickup-services.com/524'
]

start = time.time()
thread = [MyThread(url) for url in urls]
for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

for thread in threads:
