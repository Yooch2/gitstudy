-- INNER JOIN : 양쪽에 다 있는 행만
SELECT s.이름, d.학과명
FROM   학생 s
INNER JOIN 학과 d ON s.학과코드 = d.학과코드;

-- LEFT OUTER JOIN : 왼쪽은 다 나오고, 짝이 없으면 NULL
SELECT s.이름, d.학과명
FROM   학생 s
LEFT OUTER JOIN 학과 d ON s.학과코드 = d.학과코드;

-- SELF JOIN : 같은 테이블을 두 번 쓴다 (멘토 매칭)
SELECT a.이름 AS 후배, b.이름 AS 멘토
FROM   학생 a
JOIN   학생 b ON a.멘토학번 = b.학번;

-- 하위 질의(서브쿼리)
SELECT 이름
FROM   학생
WHERE  학과코드 IN (SELECT 학과코드 FROM 학과 WHERE 단과대 = '공과대학');
