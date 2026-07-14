from database import create_tables, create_logs_table, create_default_admin
from login import login_screen

create_tables()
create_logs_table()
create_default_admin()

login_screen()