from app.core.dbsession import get_db
from app.sqls.ombmm_sqls import select_members

def retrieve_members(stype: str = None, sval: str = None):
    print(f"[회원조회] (파라미터) type: {stype}, value: {sval}")
    memberlist = select_members(next(get_db()), stype=stype, sval=sval)
    print(f"[회원조회] 결과 ---\n{memberlist}")
    return memberlist