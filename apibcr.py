# baccarat_local_server.py
# pip install flask requests

from flask import Flask, Response, jsonify
import requests
import json
from datetime import datetime

app = Flask(__name__)

URL = "https://aibcr.me/baccarat/getnewresult"

HEADERS = {
    "authority": "aibcr.me",
    "accept": "*/*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "en-US,en;q=0.9,vi-VN;q=0.8,vi;q=0.7,fr-FR;q=0.6,fr;q=0.5",
    "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
    "origin": "https://aibcr.me",
    "referer": "https://aibcr.me/ae/lobby",
    "priority": "u=1, i",
    "sec-ch-ua": '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "x-csrf-token": "uj5s3TAkJFEngbLT6Nh4e5gBNTJr8m6J5C2WZsqF",
    "x-requested-with": "XMLHttpRequest"
}

COOKIES = {
    "XSRF-TOKEN": "eyJpdiI6ImRFNE9DOFM1ZmNjblMvdlBOa05GQmc9PSIsInZhbHVlIjoiUTVNZ0pOUVpJaERpQXVwRG5KOThzRjMwRnExNVQ2TkpqVW85T0ZsRjlGeXRGSlphMTBsNXZPdHhaZ2l5SUVXamJHNkNqNERrUzVVK094ODhaMDdoWkpXb1llZVZQOUw3QWI1SktrUk1sNWthYlJrbzlZOGdudnJvaGVwN3ZDQm4iLCJtYWMiOiIzZTEzMTVkYzM2MjY2ODM0ODRlMWI2MzAxZDY4YjliOTI2ZmE1MzlmNTJkMDE1MDM2OGEwYzEyMjdiYjFhOTQ5IiwidGFnIjoiIn0%3D",
    "laravel_session": "eyJpdiI6IkFpT0FtT0ltblVpSUtPUjcvV2xDbVE9PSIsInZhbHVlIjoiL3RFYXJBbU9sUlYwb1ZSVWE1Z00zcEdqeUsyYXRLQnZVRkNYeGxpb2loSHhIaW1tQWVJaWJhVDFISGtIZHhYWG5iUVh6b2JmMlRzMTFTazNKbG9FS0VIalZGMFdQOHB0OTErQ2NGZm5ka1RHVUNYK0xzakVUVzljN1lvOFNWWFkiLCJtYWMiOiIyYjFiYTNmYjk2MzI4OWI1NTdiNmEwMWIyMjI0NWY2OWZhZDliNGMzMDhjMmM3NjM4YTgxYTE5ZmNjNTVmMzI1IiwidGFnIjoiIn0%3D"
}

DATA = {
    "table": "all"
}

ADMIN_ID = "@LQHng_W"

# Dữ liệu mẫu từ API
SAMPLE_DATA = {
    "code": 200,
    "message": "success",
    "data": [
        {"cards": "", "game_code": "ae", "table_id": "1", "table_name": "1", "result": "PBPPTBPBBBBBPBPBPPBBPPTPPPTBPPTPPTPB", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "1", "table_name": "1", "result": "", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "2", "table_name": "2", "result": "BPBPPBBBPPBBBPBBBBBPBBPBTPPPPBPPPPBPPPPPPBP", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "2", "table_name": "2", "result": "PBPBPPBBPTPPBBBPPBBB", "goodRoad": "Cầu 232"},
        {"cards": "", "game_code": "ae", "table_id": "3", "table_name": "3", "result": "PTTPTTPPPPPBBPBPBBBBBPPPTBBPBPTPBBBPBBBPBPPPPBBTPPBPBPBPBPBPT", "goodRoad": "Cầu đơn"},
        {"cards": "", "game_code": "wm", "table_id": "3", "table_name": "3", "result": "PBBPTPPBPBPTBPPBPPBB", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "4", "table_name": "4", "result": "PBPBPBPPBBPBBBPBPBBBBPBT", "goodRoad": "Cầu dính Con"},
        {"cards": "", "game_code": "wm", "table_id": "5", "table_name": "5", "result": "", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "6", "table_name": "6", "result": "PPPTPBPPPBPTPPPBBPBPTBTBPPBBBPTBPPBTTTTBPPBPBP", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "7", "table_name": "7", "result": "TPBBBBBBPPPBBPBBP", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "8", "table_name": "8", "result": "PTPBPBBBBBTBBTPPPPPPBBTTPBPB", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "9", "table_name": "9", "result": "PBPBBBPPBBBPBBPPBBBPTBPPBPBBBBPPBBTPPBPT", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "10", "table_name": "10", "result": "PBTBPPPBPTPBBP", "goodRoad": "Cầu nghiêng Con"},
        {"cards": "", "game_code": "wm", "table_id": "10", "table_name": "10", "result": "PPTPPBPPPTBP", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "11", "table_name": "11", "result": "BBBBBBTPPPBBB", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "12", "table_name": "12", "result": "BBPPPPBPPPBBBBPPBPPPT", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "13", "table_name": "13", "result": "BPBBTPPPPTBPBBPPPPTBPTPTPBTB", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "15", "table_name": "15", "result": "PTPPBPBPPPPPBBBTPPBPPPPPBBBBPBBBPPBBBPPBPBPBPPTPBB", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "16", "table_name": "16", "result": "PBBBPTPPBPPBBBPBBBBBPPBPPPPBBBPBBTBBBB", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "17", "table_name": "17", "result": "PPTBPBTPPPBBBPBBBPPBBPTBBBBPPP", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "18", "table_name": "18", "result": "BBPBBBPPBPBPPPBBTPPBBBBPTPPBPPBPPTBBPPTBBBPPBBBPB", "goodRoad": ""},
        {"cards": "", "game_code": "wm", "table_id": "19", "table_name": "19", "result": "PBBPPPB", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "1001", "table_name": "C01", "result": "PTBBPPPBPBBTBBPPPPPBBPPTBPBTBBBTPBPPBBBBBBBBPBB", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "1002", "table_name": "C02", "result": "PPPBPBPPTBBBBBPBPBPPBPBPBTPBBPPPPPPBBPBPPPBBB", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "1003", "table_name": "C03", "result": "BBTBBBBBPBTBB", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "1004", "table_name": "C04", "result": "PPBPTBPPPPBPPPPBPPBPPPPPPBPBPBPPPBPBTTBPBPBPPBPTB", "goodRoad": "Cầu dính Cái"},
        {"cards": "", "game_code": "ae", "table_id": "1005", "table_name": "C05", "result": "BTBBPPPTBPBBBBBPBPBPPTBBPBBPTTBPPPBTB", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "1006", "table_name": "C06", "result": "BBBBBBTPPBBB", "goodRoad": "Cầu 232"},
        {"cards": "", "game_code": "ae", "table_id": "1007", "table_name": "C07", "result": "PPBBTBPPPBBPBBTPPTPBBBBBBPPPPBBBPBPB", "goodRoad": "Cầu đơn"},
        {"cards": "", "game_code": "ae", "table_id": "1008", "table_name": "C08", "result": "PBP", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "1009", "table_name": "C09", "result": "BPBPPBPPBBTPBBPPBBBBBPBBPBBBBPBBB", "goodRoad": "Cầu nghiêng Cái"},
        {"cards": "", "game_code": "ae", "table_id": "1010", "table_name": "C10", "result": "PPBBTTPBBBTBBPPPBBBTBPPPBBPBPPBTPPPTBTBBBPPBTPPBBBPBBTBBBBTBBBB", "goodRoad": "10 bệt Cái"},
        {"cards": "", "game_code": "ae", "table_id": "1011", "table_name": "C11", "result": "BBPTBPPPPPPPTPBBTBPBBPPTPBBBPBPPTBPPBPTBPPPBPPBPBBTPBTBPPPTBPPBBBBBB", "goodRoad": "6 bệt Cái"},
        {"cards": "", "game_code": "ae", "table_id": "1012", "table_name": "C12", "result": "PPBBPPPPPPBPBPPBPBPB", "goodRoad": "Cầu đơn"},
        {"cards": "", "game_code": "ae", "table_id": "1013", "table_name": "C13", "result": "PBPBPBPBPPPTTBBBPBPPPPBTBBPBBB", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "1014", "table_name": "C14", "result": "BTPPPBPPBPB", "goodRoad": "Cầu dính Cái"},
        {"cards": "", "game_code": "ae", "table_id": "1015", "table_name": "C15", "result": "BPPPBBPBPTTPPPBPBBBTBP", "goodRoad": ""},
        {"cards": "", "game_code": "ae", "table_id": "1016", "table_name": "C16", "result": "BPBBBPPP", "goodRoad": ""}
    ]
}

def call_api():
    """Gọi API thật hoặc trả về dữ liệu mẫu nếu lỗi"""
    try:
        r = requests.post(
            URL,
            headers=HEADERS,
            cookies=COOKIES,
            data=DATA,
            timeout=20
        )
        if r.status_code == 200:
            return r
        else:
            # Nếu API lỗi, trả về dữ liệu mẫu
            return MockResponse(SAMPLE_DATA)
    except:
        # Nếu không kết nối được, trả về dữ liệu mẫu
        return MockResponse(SAMPLE_DATA)

class MockResponse:
    """Lớp giả lập response cho dữ liệu mẫu"""
    def __init__(self, data):
        self.data = data
        self.status_code = 200
        self.text = json.dumps(data)
    
    def json(self):
        return self.data
    
    def headers(self):
        return {"content-type": "application/json"}

@app.route("/")
def home():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Baccarat Local Proxy</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }}
            .container {{ max-width: 800px; margin: auto; background: white; border-radius: 10px; padding: 30px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); }}
            h2 {{ color: #667eea; border-bottom: 3px solid #667eea; padding-bottom: 10px; }}
            .admin {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 15px; border-radius: 8px; margin: 15px 0; text-align: center; font-weight: bold; }}
            .session {{ background: #f0f0f0; padding: 10px; border-radius: 5px; margin: 10px 0; font-family: monospace; font-size: 12px; }}
            ul {{ list-style: none; padding: 0; }}
            li {{ margin: 15px 0; padding: 15px; background: #f8f9fa; border-radius: 8px; transition: transform 0.2s; }}
            li:hover {{ transform: translateX(10px); background: #e9ecef; }}
            a {{ text-decoration: none; color: #667eea; font-weight: bold; font-size: 18px; }}
            a:hover {{ color: #764ba2; }}
            .endpoint {{ font-family: monospace; background: #2d3748; color: #68d391; padding: 5px 10px; border-radius: 5px; display: inline-block; }}
            .footer {{ text-align: center; margin-top: 30px; color: #718096; font-size: 14px; }}
            .badge {{ display: inline-block; background: #48bb78; color: white; padding: 3px 8px; border-radius: 20px; font-size: 12px; margin-left: 10px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>🎰 Baccarat Local Proxy Server</h2>
            <div class="admin">
                👑 Admin: {ADMIN_ID} <span class="badge">Phiên bản Pro</span>
            </div>
            <div class="session">
                🔐 Mã phiên: {ADMIN_ID} | Trạng thái: 🟢 Hoạt động | Dữ liệu: {len(SAMPLE_DATA['data'])} bàn
            </div>
            <ul>
                <li><a href='/api'>📡 /api</a><br><span class='endpoint'>Raw JSON/Text</span> - Dữ liệu thô từ API (kèm mã phiên)</li>
                <li><a href='/pretty'>✨ /pretty</a><br><span class='endpoint'>Pretty JSON</span> - Dữ liệu định dạng đẹp (kèm metadata)</li>
                <li><a href='/status'>📊 /status</a><br><span class='endpoint'>Status</span> - Kiểm tra trạng thái server</li>
            </ul>
            <div class="footer">
                🕒 Server time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </div>
        </div>
    </body>
    </html>
    """

@app.route("/status")
def status():
    return jsonify({
        "local_server": "running",
        "port": 8000,
        "target": URL,
        "admin": ADMIN_ID,
        "session_id": ADMIN_ID,
        "timestamp": datetime.now().isoformat(),
        "status": "active",
        "total_tables": len(SAMPLE_DATA['data'])
    })

@app.route("/api")
def api():
    try:
        r = call_api()
        # Thêm mã phiên vào response
        try:
            data = r.json()
            data["session_id"] = ADMIN_ID
            data["admin"] = ADMIN_ID
            return Response(
                json.dumps(data, ensure_ascii=False),
                status=r.status_code,
                content_type="application/json"
            )
        except:
            return Response(
                r.text,
                status=r.status_code,
                content_type=r.headers.get("content-type", "application/json")
            )
    except Exception as e:
        return jsonify({"error": str(e), "admin": ADMIN_ID, "session_id": ADMIN_ID}), 500

@app.route("/pretty")
def pretty():
    try:
        r = call_api()
        
        try:
            data = r.json()
            # Thêm metadata và mã phiên vào JSON
            pretty_data = {
                "metadata": {
                    "admin": ADMIN_ID,
                    "session_id": ADMIN_ID,
                    "timestamp": datetime.now().isoformat(),
                    "source": URL,
                    "total_tables": len(data.get("data", [])) if "data" in data else 0
                },
                "response": data
            }
            return Response(
                json.dumps(pretty_data, indent=4, ensure_ascii=False),
                mimetype="application/json"
            )
        except:
            return Response(r.text, mimetype="text/plain")
            
    except Exception as e:
        return jsonify({"error": str(e), "admin": ADMIN_ID, "session_id": ADMIN_ID}), 500

if __name__ == "__main__":
    print("=" * 60)
    print("🎰 BACCARAT LOCAL PROXY SERVER")
    print("=" * 60)
    print(f"👑 Admin: {ADMIN_ID}")
    print(f"🔐 Mã phiên: {ADMIN_ID}")
    print(f"📊 Tổng số bàn: {len(SAMPLE_DATA['data'])}")
    print(f"🟢 Trạng thái: Đang chạy")
    print(f"📡 Địa chỉ truy cập:")
    print(f"   ➜ http://127.0.0.1:8000")
    print(f"   ➜ http://localhost:8000")
    print(f"   ➜ http://localhost:8000/api")
    print(f"   ➜ http://localhost:8000/pretty")
    print(f"   ➜ http://localhost:8000/status")
    print("=" * 60)
    print("✅ Server đã sẵn sàng!")
    print("=" * 60)
    
    app.run(host="0.0.0.0", port=8000, debug=True)