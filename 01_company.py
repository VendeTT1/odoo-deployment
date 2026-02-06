# 01_company.py
from auth import models, uid, DB, PASSWORD

company_name = "Client THREE"
phone = "+212600000000"
domain = "https://client3.example.com"

company_ids = models.execute_kw(
    DB, uid, PASSWORD,
    'res.company', 'search',
    [[('name', '=', company_name)]],
    {'limit': 1}
)

if company_ids:
    company_id = company_ids[0]
    print("Company already exists:", company_id)
else:
    company_id = models.execute_kw(
        DB, uid, PASSWORD,
        'res.company', 'create',
        [{
            'name': company_name,
            'phone': phone,
            'website': domain
        }]
    )
    print("Company created:", company_id)
