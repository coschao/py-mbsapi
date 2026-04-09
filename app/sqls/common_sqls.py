from sqlalchemy import text
from sqlalchemy.orm import Session

def select_current_time(db: Session):
    #query = text("SELECT TO_CHAR(SYSDATE, 'YYYY-MM-DD HH24:MI:SS') as current_time FROM DUAL")
    dtformat = 'YYYY-MM-DD HH24:MI:SS'
    query = text(f"""
        /* sqlid : common_sqls.select_current_time */
        SELECT  TO_CHAR(SYSDATE, '{dtformat}') as current_time 
        FROM    DUAL
    """)
    print("Executing SQL:", query)
    result = db.execute(query).fetchone()

    return {"status": "success", "current_time": result[0]}