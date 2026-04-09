#from app.core.dbsession import get_db
import app.sqls.sys_sqls as sys_sqls

def retrieve_db_version():
    verinfo = sys_sqls.select_db_version()
    print(f"[DB버전조회] 결과 ---\n{verinfo}")
    return verinfo

def retrieve_db_parameters(name: str = None):
    dbparams = sys_sqls.select_db_parameters(name)
    print(f"[DB파라미터조회] 결과 ---\n{dbparams}")
    return dbparams

def retrieve_user_tables(prefix: str = None):
    usertables = sys_sqls.select_user_tables(prefix)
    print(f"[사용자테이블조회] 결과 ---\n{usertables}")
    return usertables

def retrieve_table(owner: str, table_name: str):
    table = sys_sqls.geta_table(owner, table_name)
    print(f"[테이블정보] 결과 ---\n{table}")
    return table

def retrieve_tables(owner: str, prefix: str = None):
    tables = sys_sqls.select_tables(owner, prefix)
    print(f"[테이블목록] 결과 ---\n{tables}")
    return tables

def retrieve_tab_comments(owner: str, prefix: str = None):
    tab_comments = sys_sqls.select_tab_comments(owner, prefix)
    print(f"[테이블주석목록] 결과 ---\n{tab_comments}")
    return tab_comments

def retrieve_tab_comment(owner: str, table_name: str):
    tab_comment = sys_sqls.geta_tab_comment(owner, table_name)
    print(f"[테이블주석정보] 결과 : {tab_comment}")
    return tab_comment

def retrieve_tab_columns(owner: str, table_name: str):
    tab_columns = sys_sqls.select_tab_columns(owner, table_name)
    print(f"[테이블컬럼] 결과 ---\n{tab_columns}")
    return tab_columns

def retrieve_col_comments(owner: str, table_name: str, colnm_prefix: str = None):
    col_comments = sys_sqls.select_col_comments(owner, table_name, colnm_prefix)
    print(f"[컬럼주석목록] 결과 ---\n{col_comments}")
    return col_comments

def retrieve_indexes(owner: str, table_name: str):
    indexes = sys_sqls.select_indexes(owner, table_name)
    print(f"[인덱스목록] 결과 ---\n{indexes}")
    return indexes

def retrieve_ind_columns(owner: str, table_name: str, index_name: str = None):
    ind_columns = sys_sqls.select_ind_columns(owner, table_name, index_name)
    print(f"[인덱스컬럼목록] 결과 ---\n{ind_columns}")
    return ind_columns

def retrieve_constraints(owner: str, table_name: str):
    constraints = sys_sqls.select_constraints(owner, table_name)
    print(f"[제약조건목록] 결과 ---\n{constraints}")
    return constraints

def retrieve_cons_columns(owner: str, table_name: str, cons_name: str):
    cons_columns = sys_sqls.select_cons_columns(owner, table_name, cons_name)
    print(f"[제약조건컬럼목록] 결과 ---\n{cons_columns}")
    return cons_columns
