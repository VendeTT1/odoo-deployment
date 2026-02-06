# 02_client_user.py
from auth import models, uid, DB, PASSWORD

company_id = 2  # adjust if needed
email = "client@client3.com"
user_password = "client_password"

user_ids = models.execute_kw(
    DB, uid, PASSWORD,
    'res.users', 'search',
    [[('login', '=', email)]],
    {'limit': 1}
)

if user_ids:
    print("Client user already exists:", user_ids[0])
else:
    user_id = models.execute_kw(
        DB, uid, PASSWORD,
        'res.users', 'create',
        [{
            'name': "Client THREE Admin",
            'login': email,
            'email': email,
            'password': user_password,
            'company_id': company_id,
            'company_ids': [(6, 0, [company_id])]
        }]
    )
    print("Client user created:", user_id)
