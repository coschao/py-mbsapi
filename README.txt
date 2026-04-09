

pip freeze > requirements.txt


(.venv) ... > pip list
Package            Version
------------------ ---------
annotated-doc      0.0.4
annotated-types    0.7.0
anyio              4.13.0
Authlib            1.6.9
beautifulsoup4     4.14.3
certifi            2026.2.25
cffi               2.0.0
charset-normalizer 3.4.6
click              8.3.1
colorama           0.4.6
cryptography       46.0.6
dataclasses        0.6
fastapi            0.135.2
greenlet           3.3.2
h11                0.16.0
httptools          0.7.1
idna               3.11
joblib             1.5.3
Korpora            0.2.0
numpy              2.4.4
oracledb           3.4.2
pip                26.0.1
psutil             7.2.2
pycparser          3.0
pydantic           2.12.5
pydantic_core      2.41.5
PyJWT              2.12.1
python-dotenv      1.2.2
PyYAML             6.0.3
requests           2.33.1
scikit-learn       1.8.0
scipy              1.17.1
soupsieve          2.8.3
soynlp             0.0.493
SQLAlchemy         2.0.48
starlette          1.0.0
threadpoolctl      3.6.0
tqdm               4.67.3
typing_extensions  4.15.0
typing-inspection  0.4.2
urllib3            2.6.3
uvicorn            0.42.0
watchfiles         1.1.1
websockets         16.0
xlrd               2.0.2



--------------------------------------------------

@rem echo "# py-mbsapi" >> README.md

git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/coschao/laam-tokenizer.git
git push -u origin main

