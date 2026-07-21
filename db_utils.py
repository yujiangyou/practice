import pymysql
from config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME
#数据库连接和查询
def get_db_connection():
    connection = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset='utf8mb4'
    )
    return connection
#查询商品信息
def get_goods_by_id(goods_id):
    #防止finally报错，先定义connection为None    
    connection = None
    connection = get_db_connection()
    try:
        #with语句会自动关闭游标，防止数据库连接泄漏
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            sql = "SELECT id,name,retail_price,deleted FROM litemall_goods WHERE id = %s"
            cursor.execute(sql, (goods_id,))
            return cursor.fetchone()  
    #finally优先级高于return，先关闭数据库再返回数据，防止数据库连接泄漏    
    finally:
        if connection: 
            connection.close()
#按商品编号查询
def get_goods_by_sn(goods_sn):
    connection = None
    connection = get_db_connection()
    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            sql = "SELECT id, name, goods_sn, deleted FROM litemall_goods WHERE goods_sn = %s"
            cursor.execute(sql, (goods_sn,))
            return cursor.fetchone()
    finally:
        if connection:
            connection.close()
