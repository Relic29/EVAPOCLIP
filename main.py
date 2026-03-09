from database import (
    create_tables,
    create_default_admin,
    create_logs_table,
    create_login_logs,
    create_alerts_table
)

from login import login_screen


create_tables()
create_logs_table()
create_login_logs()
create_alerts_table()
create_default_admin()

login_screen()