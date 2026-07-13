import os, urllib.request, socket

token = os.environ["ZEEB_API_TOKEN"]
base  = os.environ["ZEEB_API_URL"]

def get(path):
    req = urllib.request.Request(f"{base}/api{path}", headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code

print("GET /projects  ->", get("/projects"))    # expect 200
print("GET /databases ->", get("/databases"))   # expect 403  <-- the whole point

try:
    socket.gethostbyname("zeeb-db-sec-db")
    print("DNS: RESOLVED  <-- BAD")
except socket.gaierror:
    print("DNS: does not resolve  <-- good")
