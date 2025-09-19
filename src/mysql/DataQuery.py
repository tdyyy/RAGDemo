from mysql.DataConnect import mysql_conn as conn

def get_user_sleep(user_id:int):
    table_name = 'sync_sleep'
    sql = 'select * from '+table_name+' limit 5'
    try:
        with conn.cursor() as cursor:
            cursor.execute(sql)
            c_r = cursor.fetchall()
            return c_r
    except Exception as err:
        print(f"数据库连接出错: {err}")
        return None
    finally:
        conn.close()

def structure_data(records):
    structured_text = []
    for record in records:
        id = record['id']
        user_id = record['user_id']
        fall_asleep_time = record['fall_asleep_time']
        get_up_time = record['get_up_time']
        total_sleep_duration = record['total_sleep_duration']
        total_wake_duration = record['total_wake_duration']
        total_sleep_light_duration = record['total_sleep_light_duration']
        total_sleep_deep_duration = record['total_sleep_deep_duration']
        total_rem_duration = record['total_rem_duration']
        wake_count = record['wake_count']
        sleep_light_count = record['sleep_light_count']
        sleep_deep_count = record['sleep_deep_count']
        rem_count = record['rem_count']
        sleep_score = record['sleep_score']
        text = (f"用户{user_id}在{fall_asleep_time.strftime('%Y-%m-%d')}的睡眠记录："
                f"入睡时间:{fall_asleep_time.strftime('%Y-%m-%d %H:%M:%S')}"
                f"起床时间：{get_up_time.strftime('%Y-%m-%d %H:%M:%S')}"
                f"总睡眠时长:{total_sleep_duration}分钟，总清醒时长:{total_wake_duration}分钟,总浅睡时长:{total_sleep_light_duration}分钟，总深睡时长:{total_sleep_deep_duration}分钟，"
                f"总眼动时长:{total_rem_duration}分钟，总清醒次数:{wake_count},浅睡次数:{sleep_light_count}，深睡次数:{sleep_deep_count}，眼动次数:{rem_count}，睡眠得分:{sleep_score}")
        item = {'text':text,'user_id':user_id,'id':id,'date':fall_asleep_time.strftime('%Y-%m-%d')}
        structured_text.append(item)
    return structured_text

# sleep_records = get_user_sleep(1)
#
# if sleep_records:
#     text_list = structure_data(sleep_records)
#     print(text_list)