from app.core.dbsession import get_db
from app.sqls.common_sqls import select_current_time

def retrieve_current_time():
    memberlist = select_current_time(next(get_db()))
    print(f"[현재시간조회] (파라미터) 없음, 결과: {memberlist}")
    return memberlist