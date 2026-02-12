
#* odoo.conf: file for odoo configuration
#* docker -f compose <file_name> -up -d 
#* docker compose -f <file_name> run --rm <service_name> odoo -c /etc/odoo/odoo.conf -d client3_db -i base,[module1,module2,....]  --without-demo=all --stop-after-init
#* docker compose -f <file_name> restart <service_name>


#&  python <odoo_provision>.py -> set db,user,password in auth.py
#* python <auth.py>
#* python 01_company.py
#* python 02_client.py

#? TO DO 
#? keep the default admin enabled but change it's credentials
#? create another admin user with platform admin rights and disable the default admin then run the scripts below in red
#? use either env variables or a config file to store sensitive data like passwords instead of hardcoding them in the scripts 
#! python 03_platform_admin.py
#! python 04_disable_default_admin.


#^ run thr follwing script only if you want to re-enable the default admin user
#^ python 05__enable_admin.py

