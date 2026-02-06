# 00_auth.py
import xmlrpc.client

URL = "http://localhost:8068"
DB = "client3_db"
# USERNAME = "admin"
# PASSWORD = "admin"
USERNAME = "you@platform.com"
PASSWORD = "STRONG_SUPER_PASSWORD"

common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common")
uid = common.authenticate(DB, USERNAME, PASSWORD, {})

if not uid:
    raise Exception("Authentication failed")

models = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/object")
