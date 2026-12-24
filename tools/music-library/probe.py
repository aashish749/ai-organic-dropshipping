import asyncio,sys,time
from shazamio import Shazam, HTTPClient
from aiohttp_retry import ExponentialRetry
async def m():
    sh=Shazam(http_client=HTTPClient(retry_options=ExponentialRetry(attempts=1)))
    t=time.time()
    try:
        r=await asyncio.wait_for(sh.recognize(sys.argv[1]),40); print('OK',(r.get('track') or {}).get('title'), round(time.time()-t,1))
    except Exception as e: print(type(e).__name__, str(e)[:100], round(time.time()-t,1))
asyncio.run(m())
