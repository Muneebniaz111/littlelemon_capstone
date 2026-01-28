import pymysql

# Install PyMySQL as MySQLdb
pymysql.install_as_MySQLdb()

# Override version check
pymysql.version_info = (2, 2, 4, "final", 0)