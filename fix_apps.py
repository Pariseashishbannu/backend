import os

apps = [
    'users', 'parishes', 'parishioners', 'sacraments', 
    'finance', 'reports', 'communications', 'ministries', 'core'
]
base_dir = r'c:\Users\bannu\church crm\diocese_crm\apps'

for app in apps:
    app_config_path = os.path.join(base_dir, app, 'apps.py')
    if os.path.exists(app_config_path):
        with open(app_config_path, 'r') as f:
            content = f.read()
        
        # Replace name = 'appname' with name = 'apps.appname'
        new_content = content.replace(f"name = '{app}'", f"name = 'apps.{app}'")
        
        with open(app_config_path, 'w') as f:
            f.write(new_content)
            print(f"Updated {app}")
