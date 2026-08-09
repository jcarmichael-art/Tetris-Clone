CREATE TABLE pieces (
    id INT,
    name VARCHAR(30),
    color VARCHAR(10),
    sequence VARCHAR(9)
);

--blocks structured by binary sequence
--EX: L Block *050*
--            *050*
--            *055*
--initial blocks. will expand if a 4 X 4 grid is used
--numbers 1-5 determine color


INSERT INTO pieces (id, name, color, sequence)
VALUES
(1, 'Line Block', 'Bright Blue', 010010010),
(2, 'Square Block', 'Deep Violet', 330330000),
(3, 'L Block', 'Midnight Blue', 050050055),
(4, 'T Block', 'Midnight Blue', 050555000),
(5, 'J Block', 'Crimson', 220022000),
(6, 'Z Block', 'Crimson', 220022000),
(7, 'S Block', 'Muted Olive', 044440000);



