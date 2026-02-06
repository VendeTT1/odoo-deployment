# 04_disable_default_admin.py
from auth import models, uid, DB, PASSWORD

DEFAULT_ADMIN_ID = 2

models.execute_kw(
    DB, uid, PASSWORD,
    'res.users', 'write',
    [[DEFAULT_ADMIN_ID], {'active': False, 'login': 'disabled_admin'}]
)

print("Default admin disabled & renamed")
