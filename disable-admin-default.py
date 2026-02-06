import xmlrpc.client
models.execute_kw(
    db, admin_uid, admin_password,
    'res.users', 'write',
    [[2], {
        'active': False
    }]
)
