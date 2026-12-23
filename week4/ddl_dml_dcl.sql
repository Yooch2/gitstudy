-- DDL : 구조를 정의한다
CREATE TABLE 학생 (
    학번     CHAR(9)     PRIMARY KEY,
    이름     VARCHAR(20) NOT NULL,
    학과코드 CHAR(4),
    학년     INT         DEFAULT 1,
    CHECK (학년 BETWEEN 1 AND 4),
    FOREIGN KEY (학과코드) REFERENCES 학과(학과코드) ON DELETE CASCADE
);

ALTER TABLE 학생 ADD 연락처 VARCHAR(20);

-- DML : 데이터를 조작한다
INSERT INTO 학생 (학번, 이름, 학과코드, 학년)
VALUES ('202202614', '유창희', 'CS01', 3);

UPDATE 학생 SET 학년 = 4 WHERE 학번 = '202202614';
DELETE FROM 학생 WHERE 학년 > 4;

-- 그룹 함수 : WHERE는 그룹화 전, HAVING은 그룹화 후
SELECT 학과코드, COUNT(*) AS 인원, AVG(학년) AS 평균학년
FROM   학생
WHERE  학년 >= 2              -- 먼저 개별 행을 걸러낸다
GROUP BY 학과코드
HAVING COUNT(*) >= 3          -- 묶은 결과를 걸러낸다
ORDER BY 인원 DESC;

-- DCL : 권한을 통제한다
GRANT SELECT, INSERT ON 학생 TO 사용자1 WITH GRANT OPTION;
REVOKE SELECT ON 학생 FROM 사용자1 CASCADE;
