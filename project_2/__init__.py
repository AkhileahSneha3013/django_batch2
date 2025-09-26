import pymysql

# Trick Django into thinking it’s MySQL 8.0
pymysql.version_info = (1, 4, 6, "final", 0)
pymysql.install_as_MySQLdb()

from django.db.backends.mysql.base import DatabaseWrapper

# Monkey-patch to bypass MariaDB version check
def _is_mysql(self):
    return True
DatabaseWrapper._is_mysql = _is_mysql
