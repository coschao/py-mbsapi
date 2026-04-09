from sqlalchemy import text
from sqlalchemy.orm import Session
import app.core.dbsession as dbsession
from app.sqls import xsql

def select_db_version():
    db = next(dbsession.get_db())
    sql = text(
    """
        /* sys_sqls.select_db_version */
        SELECT * FROM v$version
    """)
    return xsql.select_one(sql, logger="select_db_version", db=db)

def select_db_parameters(name: str = None):
    condition  = f"WHERE PARAMETER LIKE '%{name.upper()}%'" if name else ""
    sql = text(
    f"""
        /* sys_sqls.selectDbParameters */
        SELECT * FROM nls_database_parameters
        {condition}
    """)
    return xsql.select_list(sql, logger="select_db_parameters")

def select_user_tables(prefix: str = None):
    condition = f"WHERE t.TABLE_NAME LIKE '{prefix.upper()}%'" if prefix else ""
    sql = text(
    f"""
        /* sys_sqls.selectUserTables */
        SELECT t.* FROM USER_TABLES t
        {condition}
        ORDER BY t.TABLE_NAME
    """)
    return xsql.select_list(sql, logger="select_user_tables")

def geta_table(owner: str, table_name: str = None):
    sql = text(
    f"""
        /* sys_sqls.selectTable */
        SELECT  * 
        FROM    ALL_TABLES t
        WHERE   t.OWNER = '{owner.upper()}'
        AND     t.TABLE_NAME = '{table_name.upper()}'
    """)
    return xsql.select_one(sql, logger="geta_table")

def select_tables(owner: str, prefix: str = None):
    condition = f"AND     t.TABLE_NAME LIKE '{prefix.upper()}%'" if prefix else ""
    sql = text(
    f"""
        /* sys_sqls.selectTables */
        SELECT  * 
        FROM    ALL_TABLES t
        WHERE   t.OWNER = '{owner.upper()}'
        {condition}
        ORDER BY t.OWNER, t.TABLE_NAME
    """)
    return xsql.select_list(sql, logger="select_tables")

def select_tab_comments(owner: str, prefix: str = None):
    condition = f"AND     tc.TABLE_NAME LIKE '{prefix.upper()}%'" if prefix else ""
    sql = text(
    f"""
        /* sys_sqls.selectTableComments */
        SELECT  * 
        FROM    ALL_TAB_COMMENTS tc
        WHERE   tc.OWNER = '{owner.upper()}'
        {condition}
        ORDER BY tc.OWNER, tc.TABLE_NAME
    """)
    return xsql.select_list(sql, logger="select_tab_comments")

def geta_tab_comment(owner: str, table_name: str):
    sql = text(
    f"""
        /* sys_sqls.selectTable */
        SELECT  * 
        FROM    ALL_TAB_COMMENTS tc
        WHERE   tc.OWNER = '{owner.upper()}'
        AND     tc.TABLE_NAME = '{table_name.upper()}'
    """)
    return xsql.select_one(sql, logger="geta_tab_comment")

def select_tab_columns(owner: str, table_name: str):
    sql = text(
    f"""
        /* sys_sqls.selectTabColumns */
        SELECT  * 
        FROM    ALL_TAB_COLUMNS tc
        WHERE   tc.OWNER = '{owner.upper()}'
        AND     tc.TABLE_NAME = '{table_name.upper()}'
        ORDER  	BY tc.COLUMN_ID
    """)
    return xsql.select_list(sql, logger="select_tab_columns")


def select_col_comments(owner: str, table_name: str, colnm_prefix: str = None):
    condition = f"AND     tc.COLUMN_NAME like '{colnm_prefix.upper()}%'" if colnm_prefix else ""
    sql = text(
    f"""
        /* sys_sqls.selectColComments */
        SELECT  tc.COLUMN_ID, cc.*
        FROM    ALL_TAB_COLUMNS  tc
        LEFT
        JOIN	ALL_COL_COMMENTS cc ON ( cc.OWNER = tc.OWNER AND cc.TABLE_NAME = tc.TABLE_NAME AND cc.COLUMN_NAME = tc.COLUMN_NAME )
        WHERE   tc.OWNER = '{owner.upper()}'
        AND     tc.TABLE_NAME = '{table_name.upper()}'
        {condition}
        ORDER  	BY tc.COLUMN_ID
    """)
    return xsql.select_list(sql, logger="select_col_comments")

def select_indexes(owner: str, table_name: str):
    sql = text(
    f"""
        /* sys_sqls.selectIndexes */
        SELECT  *
        FROM    ALL_INDEXES  x
        WHERE   x.OWNER = '{owner.upper()}'
        AND     x.TABLE_NAME = '{table_name.upper()}'
        ORDER  	BY x.INDEX_NAME
    """)
    return xsql.select_list(sql, logger="select_indexes")

def select_ind_columns(owner: str, table_name: str, index_name: str = None):
    condition = f"AND     xc.INDEX_NAME = '{index_name.upper()}'" if index_name else ""
    sql = text(
    f"""
        /* sys_sqls.selectIndColumns */
        SELECT  xc.*
        FROM    ALL_IND_COLUMNS  xc
        WHERE   xc.TABLE_OWNER = '{owner.upper()}'
        AND     xc.TABLE_NAME = '{table_name.upper()}'
        {condition}
        ORDER  	BY xc.INDEX_NAME, xc.COLUMN_POSITION
    """)
    return xsql.select_list(sql, logger="select_ind_columns")

def select_constraints(owner: str, table_name: str):
    sql = text(
    f"""
        /* sys_sqls.selectConstraints */
        SELECT  uc.*
        FROM    USER_CONSTRAINTS uc
        WHERE   uc.OWNER = '{owner.upper()}'
        AND     uc.TABLE_NAME = '{table_name.upper()}'
        ORDER  	BY uc.CONSTRAINT_NAME
    """)
    return xsql.select_list(sql, logger="select_constraints")

def select_cons_columns(owner: str, table_name: str, cons_name: str):
    sql = text(
    f"""
        /* sys_sqls.selectConsColumns */
        SELECT  ucc.*
        FROM    USER_CONS_COLUMNS ucc
        WHERE   ucc.OWNER = '{owner.upper()}'
        AND     ucc.TABLE_NAME = '{table_name.upper()}'
        AND     ucc.CONSTRAINT_NAME = '{cons_name.upper()}'
        ORDER  	BY ucc.CONSTRAINT_NAME, ucc.POSITION, ucc.COLUMN_NAME
    """)
    return xsql.select_list(sql, logger="select_cons_columns")