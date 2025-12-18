from fastapi import FastAPI, Request

app = FastAPI()
@app.get("/")
def home():
    return {"message": "FastAPI running", "ปกติ" : "ใช้งานได้"}

@app.post("/lazada/callback")
async def lazada_callback(request: Request):
    data = await request.json()
    print("📩 Lazada Callback Received:", data)
    return {"status": "ok"}

@app.post("line/webhook")
async def line_webhook(request: Request):
    body = await request.json()

    events = body.get("events", [])
    db = get_db()
    cursor = db.cursor()

    for event in events:
        if event["type"] == "message":
            user_id = event["source"]["userId"]
            message_type = event["message"]["type"]
            message_text = event["message"]["text"]
            timestamp = datetime.fromtimestamp(event["timestamp"]/1000)

            sql = """
                INSERT INTO messages (platform, user_id, message_type, message_text, created_at)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(sql, ("line", user_id, message_type, message_text, timestamp))

    cursor.close()
    db.close()

    return {"status": "ok"}