import http.server
import socketserver
import json
import os
import urllib.request
import urllib.parse

DATA_FILE = "jams_data.json"
PORT = int(os.environ.get("PORT", 8080))

OL_SEARCH = "https://" + "openlibrary.org" + "/search.json?title="
OL_COVER = "https://" + "covers.openlibrary.org" + "/b/id/"

def fetch_book_cover(title):
    try:
        query = urllib.parse.quote(title)
        url = f"{OL_SEARCH}{query}&limit=1"
        req = urllib.request.Request(url, headers={"User-Agent": "JAMSBookClub/1.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("docs") and data["docs"][0].get("cover_i"):
                cover_id = data["docs"][0]["cover_i"]
                return f"{OL_COVER}{cover_id}-M.jpg"
    except Exception:
        pass
    return ""

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    starter = {
        "current_book": {
            "title": "Percy Jackson: The Lightning Thief",
            "cover": fetch_book_cover("Percy Jackson: The Lightning Thief")
        },
        "meetup": {
            "when": "January 7th Lunch",
            "goal": "Read up to Chapter 10"
        },
        "suggestions": [
            {
                "title": "Percy Jackson: The Lightning Thief",
                "cover": fetch_book_cover("Percy Jackson: The Lightning Thief"),
                "why": "Super funny main character, nonstop action, and Greek gods in the modern world!",
                "reviews": [
                    {"member": "Arina", "rating": "⭐⭐⭐⭐⭐", "text": "10/10 start to the series!"},
                    {"member": "Jhanvi", "rating": "⭐⭐⭐⭐⭐", "text": "Couldn't put it down."}
                ]
            }
        ],
        "monthly_picks": {}
    }
    save_data(starter)
    return starter

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

class JAMSBackend(http.server.BaseHTTPRequestHandler):
    def _send_json(self, payload, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))

    def do_OPTIONS(self):
        self._send_json({"ok": True})

    def do_GET(self):
        if self.path == "/data":
            self._send_json(load_data())
        else:
            self._send_json({"message": "JAMS Book Club Backend is running!"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length).decode("utf-8")) if length else {}
        data = load_data()

        if self.path == "/add-book":
            title = body.get("title", "").strip()
            if title:
                data["suggestions"].append({
                    "title": title,
                    "cover": fetch_book_cover(title),
                    "why": body.get("why", "Recommended by the squad!"),
                    "reviews": []
                })
                save_data(data)
        elif self.path == "/add-review":
            idx = body.get("index", -1)
            if 0 <= idx < len(data["suggestions"]):
                data["suggestions"][idx]["reviews"].append({
                    "member": body.get("member", "Jhanvi"),
                    "rating": body.get("rating", "⭐⭐⭐⭐⭐"),
                    "text": body.get("text", "")
                })
                save_data(data)
        elif self.path == "/delete-book":
            idx = body.get("index", -1)
            if 0 <= idx < len(data["suggestions"]):
                data["suggestions"].pop(idx)
                save_data(data)
        elif self.path == "/set-current":
            title = body.get("title", "").strip()
            if title:
                data["current_book"] = {"title": title, "cover": fetch_book_cover(title)}
                save_data(data)
        elif self.path == "/set-meetup":
            data["meetup"] = {
                "when": body.get("when", "TBD").strip() or "TBD",
                "goal": body.get("goal", "Keep reading!").strip() or "Keep reading!"
            }
            save_data(data)
        elif self.path == "/set-month":
            month = body.get("month", "")
            title = body.get("title", "").strip()
            if month and title:
                data["monthly_picks"][month] = {"title": title, "cover": fetch_book_cover(title)}
                save_data(data)

        self._send_json(data)

print(f"Starting JAMS Backend on port {PORT}...")
load_data()
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", PORT), JAMSBackend) as httpd:
    print(f"Backend is LIVE on port {PORT}")
    httpd.serve_forever()
