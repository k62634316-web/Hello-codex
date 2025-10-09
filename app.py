from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

# --- 학습용: 메모리 저장소(실서비스는 DB 사용) ---
users = {}  # key: email, value: {name, email, password_hash}

def hash_password(raw: str) -> str:
    # 학습용 간단 해시 (실서비스는 bcrypt/argon2 + salt 사용!)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()

@app.get("/")
def home():
    return "Hello, Codex!"

@app.post("/signup")
def signup():
    """
    요청 JSON 예:
    {
      "email": "user@example.com",
      "password": "secret123",
      "name": "김경집"
    }
    """
    data = request.get_json(silent=True) or {}

    # 1) 필수값 검증
    required = ["email", "password", "name"]
    missing = [k for k in required if not data.get(k)]
    if missing:
        return jsonify({
            "ok": False,
            "error": f"필수값 누락: {', '.join(missing)}"
        }), 400

    email = data["email"].strip().lower()
    password = data["password"]
    name = data["name"].strip()

    # 2) 간단 검증
    if "@" not in email:
        return jsonify({"ok": False, "error": "이메일 형식이 올바르지 않습니다."}), 400
    if len(password) < 6:
        return jsonify({"ok": False, "error": "비밀번호는 6자 이상이어야 합니다."}), 400
    if email in users:
        return jsonify({"ok": False, "error": "이미 가입된 이메일입니다."}), 409

    # 3) 저장
    users[email] = {
        "email": email,
        "name": name,
        "password_hash": hash_password(password)
    }

    # 4) 응답 (민감정보 제외)
    return jsonify({
        "ok": True,
        "user": {"email": email, "name": name}
    }), 201

@app.get("/users")
def list_users():
    """가입된 사용자 목록(비밀번호 해시는 숨김)"""
    public = [{"email": u["email"], "name": u["name"]} for u in users.values()]
    return jsonify({"ok": True, "count": len(public), "users": public})

if __name__ == "__main__":
    app.run(debug=True)