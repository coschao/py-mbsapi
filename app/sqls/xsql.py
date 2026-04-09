from sqlalchemy import text
from sqlalchemy.orm import Session
import app.core.dbsession as dbsession

""" 목록 조회시 최대 가져오기 건수 """
MAX_FETCH_SIZE = 100

def select_one(sql: text, logger: str = "geta", db: Session = None):
    """ 지정한 단건조회 sql 을 수행하고 dict로 반환

    상세한 기능 설명:

    Args:
        sql (text): sqlalchemy의 text 객체로 작성된 SQL 쿼리문.
        logger (str, optional): 로그 메시지에 사용할 식별자. 기본값은 "geta".
        db (Session, optional): SQLAlchemy 세션 객체. 기본값은 None이며, 내부에서 새 세션을 생성

    Returns:
        dict: 조회된 정보를 딕셔너리 형태로 반환. 조회 결과가 없으면 None

    Raises:
        SQLAlchemyError: SQL 실행 중 오류가 발생한 경우
    """
    if db is None:
        db = next(dbsession.get_db())
    #print(f"[{logger}] SQL:", sql)
    rawresult = db.execute(sql).fetchone()
    print(f"[{logger}] result(dict) :", rawresult._asdict())
    return rawresult._asdict()

def select_list(sql: text, logger: str = "list", db: Session = None):
    """ 지정한 목록 조회 sql 을 수행하고 dict의 list 형태로 반환

    Args:
        sql (text): sqlalchemy의 text 객체로 작성된 SQL 쿼리문.
        logger (str, optional): 로그 메시지에 사용할 식별자. 기본값은 "list".
        db (Session, optional): SQLAlchemy 세션 객체. 기본값은 None이며, 내부에서 새 세션을 생성

    Returns:
        list: 조회된 정보를 dict의 list 형태로 반환. 조회 결과가 없으면 None, []

    Raises:
        SQLAlchemyError: SQL 실행 중 오류가 발생한 경우
    """
    if db is None:
        db = next(dbsession.get_db())
    #print(f"[{logger}] SQL:", sql)
    rawresults = db.execute(sql).fetchmany(MAX_FETCH_SIZE)
    resultsize = len(rawresults)
    print(f"[{logger}] result(size) :", resultsize)
    #rawresults = db.execute(sql).fetchall()
    #print(f"[{logger}] result(raw) :", rawresults[0] if rawresults else None)
    results = []
    for result in rawresults:
        results.append(result._asdict())
    return results

