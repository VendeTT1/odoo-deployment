import xmlrpc.client

# ==================================================
# CONFIG (CHANGE ONLY THIS)
# ==================================================
# Use the actual subdomain you set in your Windows Hosts file
URL = "http://client5.experts-itn.com"       # port of the NEW container
DB = "client5_db"

# DEFAULT ADMIN (only used ONCE)
OLD_ADMIN_LOGIN = "admin"
OLD_ADMIN_PASSWORD = "admin"

NEW_ADMIN_LOGIN = "owner@platform.local"
NEW_ADMIN_PASSWORD = "STRONG_OWNER_PASSWORD"

# CLIENT INFO
COMPANY_NAME = "Client Company"
COMPANY_PHONE = "+212600000000"
COMPANY_DOMAIN = "https://client.example.com"

CLIENT_LOGIN = "client@client.com"
CLIENT_PASSWORD = "client_password"

# ==================================================
# AUTHENTICATION
# ==================================================
common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common")
# uid = common.authenticate(DB, OLD_ADMIN_LOGIN, OLD_ADMIN_PASSWORD, {})
uid = common.authenticate(DB, OLD_ADMIN_LOGIN, OLD_ADMIN_PASSWORD, {})

if not uid:
    raise Exception("❌ Admin authentication failed")

models = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/object")

print("✅ Authenticated as default admin (first and last time)")

# ==================================================
# 1️⃣ GET DEFAULT COMPANY (DO NOT CREATE A NEW ONE)
# ==================================================
company_ids = models.execute_kw(
    DB, uid, OLD_ADMIN_PASSWORD,
    'res.company', 'search',
    [[]],
    {'order': 'id asc', 'limit': 1}
)

COMPANY_ID = company_ids[0]

models.execute_kw(
    DB, uid, OLD_ADMIN_PASSWORD,
    'res.company', 'write',
    [[COMPANY_ID], {
        'name': COMPANY_NAME,
        'phone': COMPANY_PHONE,
        'website': COMPANY_DOMAIN
    }]
)

print("✅ Default company updated")

# ==================================================
# 2️⃣ CHANGE DEFAULT ADMIN LOGIN + PASSWORD
# ==================================================
models.execute_kw(
    DB, uid, OLD_ADMIN_PASSWORD,
    'res.users', 'write',
    [[uid], {
        'login': NEW_ADMIN_LOGIN,
        'password': NEW_ADMIN_PASSWORD
    }]
)


print("✅ Default admin secured (login & password changed)")


# ==================================================
# 3️⃣ CREATE CLIENT USER (LIMITED ADMIN LATER)
# ==================================================
internal_group_id = models.execute_kw(
    DB, uid, NEW_ADMIN_PASSWORD,
    'ir.model.data', 'xmlid_to_res_id',
    ['base.group_user']
)

client_user_id = models.execute_kw(
    DB, uid, NEW_ADMIN_PASSWORD,
    'res.users', 'create',
    [{
        'name': COMPANY_NAME + " Admin",
        'login': CLIENT_LOGIN,
        'password': CLIENT_PASSWORD,
        'company_id': COMPANY_ID,
        'company_ids': [(6, 0, [COMPANY_ID])],
        # 'groups_id': []  # no system rights
        'groups_id': [(6, 0, [internal_group_id])]
    }]
)

print("✅ Client user created:", client_user_id)

# ==================================================
# DONE
# ==================================================
print("🎯 Provisioning completed successfully")
print("➡ Log in with:", NEW_ADMIN_LOGIN)

