import pymysql

from config_manager import CONFIG

mysql_conn = pymysql.connect(host=CONFIG['mysql.host'],
                             user=CONFIG['mysql.username'],
                             port=CONFIG['mysql.port'],
                             password=CONFIG['mysql.password'],
                             database=CONFIG['mysql.database'],
                             charset='utf8mb4',
                             cursorclass=pymysql.cursors.DictCursor)