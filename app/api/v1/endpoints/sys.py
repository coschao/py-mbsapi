from fastapi import APIRouter, Depends, Header, HTTPException, Path, Query
import app.services.sys_service as sys_service

"""
시스템 관련 API 엔드포인트 정의
- DB 버전 조회
- DB 파라미터 조회
- 테이블 정보 조회(단건)
- 테이블 목록 조회
- 테이블 주석 조회
- 테이블 컬럼 조회
- 테이블 컬럼 주석 조회
- 테이블 인덱스 조회
- 테이블 인덱스 컬럼 조회
- 테이블 제약조건 조회
- 테이블 제약조건 컬럼 조회

각 엔드포인트는 sys_service 모듈의 함수를 호출하여 DB에서 필요한 정보를 조회하고 반환

@see     file://../routers.py
@refer   api_router.include_router(sys.router, prefix="/api/sys", tags=["sys"])
"""

router = APIRouter()

#
# 인터셉터 역할을 할 의존성 함수 정의
#
async def x_intercept(x_secret_token: str = Header(...)):
    if x_secret_token != "X-Secret-Token":
        raise HTTPException(status_code=403, detail="Invalid X-Secret-Token")
    print(f"[x_intercept] X-Secret-Token : {x_secret_token}")
    return x_secret_token

#@router.post("/version") # 버전조회 API
@router.api_route("/db/version", methods=["GET", "POST"])
def read_version():
    versioninfo = sys_service.retrieve_db_version()
    return versioninfo

#@router.api_route("/db/parameters", methods=["GET", "POST"])
@router.get(
        "/db/parameters",
        summary="DB 파라미터 조회",
        description="DB 파라미터 정보를 반환 (참고) nls_database_parameters 뷰 조회",
        response_description="파라미터 정보 목록",
        tags=["sys"]
)
def read_db_parameters(
        token: str = Depends(x_intercept),
        name: str = Query(None, description="파라미터명칭(like 검색)")
    ):
    print(f"[DB 파라미터 조회] x-token : {token}, 파라미터 : {name}")
    dbparams = sys_service.retrieve_db_parameters(name)
    return dbparams

# @router.api_route("/db/user-table-like", methods=["GET", "POST"])
# def read_user_tables(prefix: str | None = None):
#     print(f"[사용자테이블목록c] (파라미터) prefix : '{prefix}'")
#     usertables = sys_service.retrieve_user_tables(prefix)
#     return usertables

#@router.api_route("/db/<owner>/table/<table_name>", methods=["GET", "POST"])
@router.get(
        "/db/{owner}/{table_name}/table",
        summary="테이블 정보 조회",
        description="테이블 정보를 반환 (참고) 단일 테이블 정보",
        response_description="테이블 정보를 담은 dict",
        tags=["table"]
)
def retrieve_table(owner: str, table_name: str):
    print(f"[테이블정보c] (파라미터) owner : '{owner}', table_name : '{table_name}'")
    table = sys_service.retrieve_table(owner, table_name)
    return table

#@router.get("/db/{owner}/{table_prefix}/tables", summary="테이블 목록 조회")
@router.get(
        "/db/{owner}/{table_prefix}/tables",
        summary="테이블 목록 조회",
        description="테이블 정보 목록을 반환 (참고) 여러 테이블 정보",
        response_description="테이블 정보 목록",
        tags=["table"]
)
def retrieve_tables(owner: str, table_prefix: str = None):
    print(f"[테이블목록c] (파라미터) owner : '{owner}', table_prefix : '{table_prefix}'")
    tables = sys_service.retrieve_tables(owner, table_prefix)
    print(f"[테이블목록c] 결과 ---\n{tables}")
    return tables

#@router.get("/db/{owner}/{table_prefix}/comments", summary="테이블 주석 목록 조회")
@router.get(
        "/db/{owner}/{table_prefix}/comments",
        summary="테이블 주석 목록 조회",
        description="테이블 주석 정보 목록을 반환 (참고) 여러 테이블 주석 정보",
        response_description="테이블 주석 정보 목록",
        tags=["table"]
)
def retrieve_tab_comments(owner: str, table_prefix: str = None):
    print(f"[테이블주석목록c] (파라미터) owner : '{owner}', table_prefix : '{table_prefix}'")
    tab_comments = sys_service.retrieve_tab_comments(owner, table_prefix)
    print(f"[테이블주석목록c] 결과 ---\n{tab_comments}")
    return tab_comments

#@router.get("/db/{owner}/{table_name}/comment")
@router.get(
        "/db/{owner}/{table_name}/comment",
        summary="테이블 주석 조회",
        description="테이블 주석 정보 반환 (참고) 1건 테이블 주석 정보",
        response_description="테이블 주석 정보",
        tags=["table"]
)
def retrieve_tab_comment(owner: str, table_name: str):
    print(f"[테이블주석정보c] (파라미터) owner : '{owner}', table_name : '{table_name}'")
    tab_comment = sys_service.retrieve_tab_comment(owner, table_name)
    print(f"[테이블주석정보c] 결과 : {tab_comment}")
    return tab_comment

#@router.get("/db/{owner}/{table_name}/columns")
@router.get(
        "/db/{owner}/{table_name}/columns",
        summary="테이블 컬럼 목록조회",
        description="지정한 [소유자.테이블명]에 해당하는 컬럼들의 정보를 반환",
        response_description="컬럼 정보 목록",
        tags=["sys"]
)
def retrieve_tab_columns(
        owner: str=Path(..., title="소유자", description="테이블 소유자(대소문자 구분없이 입력)"),
        table_name: str =Path(..., title="테이블 이름", description="테이블 이름(대소문자 구분없이 입력)"),
    ):
    tab_columns = sys_service.retrieve_tab_columns(owner, table_name)
    print(f"[테이블컬럼c] 결과 ---\n{tab_columns}")
    return tab_columns

#@router.get("/db/{owner}/{table_name}/{column_prefix}/col-comments")
@router.get("/db/{owner}/{table_name}/{column_prefix}/col-comments", summary="컬럼 주석 목록을 조회",)
def retrieve_col_comments(owner: str, table_name: str, column_prefix: str = None):
    """
    테이블의 컬럼 주석 목록을 조회하는 API. <br/>
    지정한 [소유자.테이블명.컬럼명접두사]에 해당하는 컬럼들의 주석 정보를 반환.

    - **owner** : 테이블 소유자
    - **table_name** : 테이블 이름
    - **column_prefix** : 컬럼 이름 접두사
    """
    col_comments = sys_service.retrieve_col_comments(owner, table_name, column_prefix)
    print(f"[컬럼주석목록] 결과 ---\n{col_comments}")
    return col_comments

#@router.get("/db/{owner}/{table_name}/indexes")
@router.get(
        "/db/{owner}/{table_name}/indexes",
        summary="테이블 인덱스 목록조회",
        description="지정한 [소유자.테이블명]에 해당하는 인덱스 정보를 반환",
        response_description="테이블 인덱스 정보 목록",
        tags=["index"]
)
def retrieve_indexes(
        owner: str=Path(..., title="테이블 소유자", description="테이블 소유자(대소문자 구분없이 입력)"),
        table_name: str =Path(..., title="테이블 이름", description="테이블 이름(대소문자 구분없이 입력)"),
    ):
    print(f"[인덱스목록c] (파라미터) owner : '{owner}', table_name : '{table_name}'")
    indexes = sys_service.retrieve_indexes(owner, table_name)
    print(f"[인덱스목록c] 결과 ---\n{indexes}")
    return indexes

#@router.get("/db/{owner}/{table_name}/ind-columns")
@router.get(
        "/db/{owner}/{table_name}/ind-columns",
        summary="테이블 인덱스 컬럼 목록조회",
        description="지정한 [소유자.테이블명]에 해당하는 인덱스의 컬럼 정보를 반환",
        response_description="테이블 인덱스 컬럼 정보 목록",
        tags=["index"]
)
def retrieve_ind_columns(
        owner: str=Path(..., title="테이블 소유자", description="테이블 소유자(대소문자 구분없이 입력)"),
        table_name: str =Path(..., title="테이블 이름", description="테이블 이름(대소문자 구분없이 입력)"),
        index_name: str=Query(..., title="인덱스 이름", description="인덱스 이름(대소문자 구분없이 입력)")
    ):
    print(f"[인덱스컬럼목록c] (파라미터) owner : '{owner}', table_name : '{table_name}', index_name : '{index_name}'")
    ind_columns = sys_service.retrieve_ind_columns(owner, table_name, index_name)
    print(f"[인덱스컬럼목록c] 결과 : {len(ind_columns)}건")
    return ind_columns

#@router.get("/db/{owner}/{table_name}/constraints")
@router.get(
        "/db/{owner}/{table_name}/constraints",
        summary="테이블 제약조건 목록조회",
        description="지정한 [소유자.테이블명]에 해당하는 제약조건 정보를 반환",
        response_description="테이블 제약조건 정보 목록",
        tags=["constraints"]
)
def retrieve_constraints(
        owner: str=Path(..., title="테이블 소유자", description="테이블 소유자(대소문자 구분없이 입력)"),
        table_name: str =Path(..., title="테이블 이름", description="테이블 이름(대소문자 구분없이 입력)"),
    ):
    print(f"[제약조건목록c] (파라미터) owner : '{owner}', table_name : '{table_name}'")
    constraints = sys_service.retrieve_constraints(owner, table_name)
    print(f"[제약조건목록c] 결과 ---\n{constraints}")
    return constraints

#@router.get("/db/{owner}/{table_name}/cons-columns")
@router.get(
        "/db/{owner}/{table_name}/cons-columns",
        summary="테이블 제약조건 컬럼 목록조회",
        description="지정한 [소유자.테이블명]에 해당하는 제약조건의 컬럼 정보를 반환",
        response_description="테이블 제약조건 컬럼 정보 목록",
        tags=["constraints"]
)
def retrieve_cons_columns(
        owner: str=Path(..., title="테이블 소유자", description="테이블 소유자(대소문자 구분없이 입력)"),
        table_name: str=Path(..., title="테이블 이름", description="테이블 이름(대소문자 구분없이 입력)"),
        cons_name: str=Query(..., title="제약조건 이름", description="제약조건 이름(필수, 대소문자 구분없이 입력)"),
    ):
    cons_columns = sys_service.retrieve_cons_columns(owner, table_name, cons_name)
    print(f"[제약조건컬럼목록c] 결과 ---\n{cons_columns}")
    return cons_columns
