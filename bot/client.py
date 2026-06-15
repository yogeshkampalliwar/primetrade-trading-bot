import hmac, hashlib, time, requests, logging
BASE_URL = "https://testnet.binancefuture.com"
logger = logging.getLogger(__name__)

class BinanceTestnetClient:
    def __init__(self, api_key, secret_key):
        self.api_key = api_key
        self.secret_key = secret_key
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _ts(self): return int(time.time()*1000)
    def _sign(self, params):
        q = "&".join(f"{k}={v}" for k,v in params.items())
        sig = hmac.new(self.secret_key.encode(),q.encode(),hashlib.sha256).hexdigest()
        return q+"&signature="+sig

    def post(self, endpoint, params):
        params["timestamp"] = self._ts()
        query = self._sign(params)
        r = self.session.post(f"{BASE_URL}{endpoint}", data=query, timeout=10)
        logger.info(f"POST {endpoint} → {r.status_code}")
        return r.json()
