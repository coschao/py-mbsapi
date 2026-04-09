from sqlalchemy import text
from sqlalchemy.orm import Session

def select_members(db: Session, stype: str = None, sval: str = None):
    nameCondition  = f"AND v.MEMBER_NM LIKE '%{sval}%'" if sval and stype == 'name' else ""
    phoneCondition = f"AND v.CELL_NO LIKE '%{sval}%'" if sval and stype == 'phone' else ""
    emailCondition = f"AND v.EMAIL LIKE '%{sval}%'" if sval and stype == 'email' else ""
    if not nameCondition and not phoneCondition and not emailCondition:
        emailCondition = "AND 10>=ROWNUM /*기본제약사항*/"
        print(f"[회원조회] 검색조건이 없습니다. 기본 제약사항 적용: {emailCondition}")

    sql = text(f"""
        /* ombmm_sqls.selectMemberList */
        WITH VT (MEMBER_NO, MEMBER_NM, EMAIL, CELL_NO, MEMBER_TYPE) AS (
            SELECT '10001001', '테스트1', 'test01@example.com' , '010-99**-**34', '10' FROM dual UNION ALL
            SELECT '10001002', '임직원2', 'empno02@example.com', '010-88**-**12', '20' FROM dual UNION ALL
            SELECT '10001003', '테스트3', 'test03@example.com' , '010-77**-**99', '10' FROM dual UNION ALL
            SELECT '10001004', '임직원4', 'empno04@example.com', '010-66**-**88', '20' FROM dual UNION ALL
            SELECT '10001005', '테스트5', 'test05@example.com' , '010-55**-**55', '10' FROM dual
        )
        SELECT v.* 
        FROM   VT v
        WHERE  1=1
        {nameCondition}
        {phoneCondition}
        {emailCondition}
        ORDER  BY v.MEMBER_NO
    """)
    #print("Executing SQL:", sql)
    results = db.execute(sql).fetchall()
    dict_list = [row._asdict() for row in results]
    return dict_list

def select_members_old(db: Session, stype: str = None, sval: str = None):
    nameCondition  = f"AND A.MBR_NM = '{sval}'" if sval and stype == 'name' else ""
    phoneCondition = f"AND A.CELL_NO = xx1.enc_varchar2_ins('{sval}', '10', 'PHONE')" if sval and stype == 'phone' else ""
    emailCondition = f"AND A.EMAIL = xx1.enc_varchar2_ins('{sval}', '10', 'MAIL')" if sval and stype == 'email' else ""
    if not nameCondition and not phoneCondition and not emailCondition:
        emailCondition = "AND 10>=ROWNUM /*기본제약사항*/"
        print(f"[회원조회] 검색조건이 없습니다. 기본 제약사항 적용: {emailCondition}")

    sql = text(f"""
        /* ombmm_sqls.selectMemberList */
        SELECT  MBR_NO memberNo
        ,       SUBSTR(MBR_NM,1,1)||LPAD('*',LENGTH(MBR_NM)-2, '*')||SUBSTR(MBR_NM, LENGTH(MBR_NM), 1) memberNm
        ,       CASE 
        WHEN LENGTHB(REGEXP_SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), '[^@]+', 1, 1)) = 1 THEN SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), 1, 1)
        WHEN LENGTHB(REGEXP_SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), '[^@]+', 1, 1)) = 2 THEN SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), 1, 2)
        WHEN LENGTHB(REGEXP_SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), '[^@]+', 1, 1)) = 3 THEN SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), 1, 3)
        WHEN LENGTHB(REGEXP_SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), '[^@]+', 1, 1)) > 3 THEN SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), 1, 3)||RPAD('*', LENGTHB(SUBSTR(REGEXP_SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), '[^@]+', 1, 1), 4)), '*')
        END||DECODE(LENGTHB(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL')), NULL, '', '@')||REGEXP_SUBSTR(XX1.DEC_VARCHAR2_SEL(EMAIL, '10', 'MAIL'), '[^@]+', 1, 2) email
        ,       REGEXP_SUBSTR(XX1.DEC_VARCHAR2_SEL(CELL_NO, '10', 'PHONE'), '[^-]+', 1, 1)||'-'||LPAD('*', LENGTHB(REGEXP_SUBSTR(XX1.DEC_VARCHAR2_SEL(CELL_NO, '10', 'PHONE'), '[^-]+', 1, 2)), '*')||'-'||REGEXP_SUBSTR(XX1.DEC_VARCHAR2_SEL(CELL_NO, '10', 'PHONE'), '[^-]+', 1, 3) cellNo
        ,       A.DRMNCY_YN drmncyYn
        ,       A.WIDR_YN widrYn
        FROM    US_MBSMGR.TMM_MBR_M A
        WHERE 1=1
        {nameCondition}
        {phoneCondition}
        {emailCondition}
        ORDER BY A.MBR_NO
    """)
    print("Executing SQL:", sql)
    results = db.execute(sql).fetchall()
    dict_list = [row._asdict() for row in results]
    return dict_list
