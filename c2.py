import sqlite3
import hashlib
import os
import hmac

from datetime import datetime, timedelta, timezone

from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, Field
from jose import jwt, JWTError


app = FastAPI()

SECRET_KEY = "change-this-secret-key"
ALGORITHM = "HS256"

conn = sqlite3.connect("shop.db", check_same_thread=False)
conn.row_factory = sqlite3.Row



conn.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    price REAL
)
""")

conn.commit()


def hash_password(password):

    salt = os.urandom(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600000
    )

    return salt.hex() + "$" + hashed.hex()


def verify_password(password, saved):

    salt_hex, hash_hex = saved.split("$")

    salt = bytes.fromhex(salt_hex)

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600000
    )

    return hmac.compare_digest(
        new_hash,
        bytes.fromhex(hash_hex)
    )



admin = conn.execute(
    "SELECT * FROM users WHERE username = ?",
    ("admin",)
).fetchone()

if admin is None:

    conn.execute("""
        INSERT INTO users(username, password, role)
        VALUES (?, ?, ?)
    """, (
        "admin",
        hash_password("admin123"),
        "admin"
    ))

    conn.commit()


class Register(BaseModel):
    username: str
    password: str = Field(min_length=6)


class Book(BaseModel):
    title: str
    author: str
    price: float = Field(gt=0)


@app.post("/register")
def register(user: Register):

    try:
        hashed = hash_password(user.password)

        conn.execute("""
            INSERT INTO users(username, password, role)
            VALUES (?, ?, ?)
        """, (
            user.username,
            hashed,
            "student"
        ))

        conn.commit()

        return {"message": "User registered successfully"}

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

def create_token(username, role):

    payload = {
        "sub": username,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


@app.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):

    user = conn.execute("""
        SELECT * FROM users WHERE username = ?
    """, (form.username,)).fetchone()

    if user is None or not verify_password(
        form.password, user["password"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = create_token(
        user["username"],
        user["role"]
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }