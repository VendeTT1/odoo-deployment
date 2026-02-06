import xmlrpc.client

url = "http://localhost:8068"
db = "client3_db"
username = "admin"
password = "admin"

# CLIENT DATA (from signup form)
company_name = "Client THREE"
email = "client@client3.com"
phone = "+212600000000"
domain = "https://client3.example.com"
user_password = "client_password"

# ------------------------
# AUTHENTICATION
# ------------------------
common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
uid = common.authenticate(db, username, password, {})

models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")

# ------------------------
# CREATE COMPANY
# ------------------------
company_id = models.execute_kw(
    db, uid, password,
     'res.company', 'create', # This is the original line, but it causes an error because 'res.company' is not accessible to the default admin
    #  'res.company', 'search',
    [{
        'name': company_name,
        'phone': phone,
        'website': domain
    }]
)

# ------------------------
# CREATE USER
# ------------------------
user_id = models.execute_kw(
    db, uid, password,
    'res.users', 'create',
    [{
        'name': company_name + " AdminUser",
        'login': email,
        'email': email,
        'password': user_password,
        'company_id': company_id,
        'company_ids': [(6, 0, [company_id])]
    }]
)

print("Company created:", company_id)
print("User created:", user_id)

# ------------------------
# GET SYSTEM ADMIN GROUP (XML-RPC SAFE)
# ------------------------
group_data = models.execute_kw(
    db, uid, password,
    'ir.model.data', 'search_read',
    [[('module', '=', 'base'), ('name', '=', 'group_system')]],
    {'fields': ['res_id'], 'limit': 1}
)

# ------------------------
# CREATE PLATFORM ADMIN (YOU)
# ------------------------
platform_admin_id = models.execute_kw(
    db, uid, password,
    'res.users', 'create',
    [{
        'name': 'Platform Super Admin',
        'login': 'you@platform.com',
        'email': 'you@platform.com',
        'password': 'STRONG_SUPER_PASSWORD',
        'groups_id': [(6, 0, [system_group_id])],
        'company_id': company_id,
        'company_ids': [(6, 0, [company_id])],
        'active': True
    }]
)

print("Platform admin created:", platform_admin_id)

# ------------------------
# DISABLE DEFAULT ADMIN
# ------------------------
DEFAULT_ADMIN_ID = 2

models.execute_kw(
    db, uid, password,
    'res.users', 'write',
    [[DEFAULT_ADMIN_ID], {
        'active': False
    }]
)

print("Default admin disabled")


models.execute_kw(
    db, uid, password,
    'res.users', 'write',
    [[DEFAULT_ADMIN_ID], {
        'login': 'disabled_admin'
    }]
)
print("Default admin login changed to 'disabled_admin'")