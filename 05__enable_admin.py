import xmlrpc.client

URL = "http://localhost:8068"
DB = "client3_db"
USERNAME = "you@platform.com"          # platform admin
PASSWORD = "STRONG_SUPER_PASSWORD"     # platform admin password

# ------------------------
# AUTH
# ------------------------
common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common")
uid = common.authenticate(DB, USERNAME, PASSWORD, {})

models = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/object")

# ------------------------
# FIND ADMIN USER
# ------------------------
admin_ids = models.execute_kw(
    DB, uid, PASSWORD,
    'res.users', 'search',
    [[('login', '=', 'disabled_admin')]]   # or 'admin'
)

if not admin_ids:
    raise Exception("Admin user not found")

# ------------------------
# RE-ACTIVATE ADMIN
# ------------------------
models.execute_kw(
    DB, uid, PASSWORD,
    'res.users', 'write',
    [admin_ids, {
        'active': True,
        'login': 'admin'
    }]
)

print("Default admin re-activated")
