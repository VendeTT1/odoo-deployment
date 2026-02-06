# 03_platform_admin.py
from auth import models, uid, DB, PASSWORD

company_id = 2
platform_login = "you@platform.com"

group_data = models.execute_kw(
    DB, uid, PASSWORD,
    'ir.model.data', 'search_read',
    [[('module', '=', 'base'), ('name', '=', 'group_system')]],
    {'fields': ['res_id'], 'limit': 1}
)

system_group_id = group_data[0]['res_id']

user_ids = models.execute_kw(
    DB, uid, PASSWORD,
    'res.users', 'search',
    [[('login', '=', platform_login)]],
    {'limit': 1}
)

if user_ids:
    print("Platform admin already exists:", user_ids[0])
else:
    admin_id = models.execute_kw(
        DB, uid, PASSWORD,
        'res.users', 'create',
        [{
            'name': 'Platform Super Admin',
            'login': platform_login,
            'email': platform_login,
            'password': 'STRONG_SUPER_PASSWORD',
            'groups_id': [(6, 0, [system_group_id])],
            'company_id': company_id,
            'company_ids': [(6, 0, [company_id])]
        }]
    )
    print("Platform admin created:", admin_id)
