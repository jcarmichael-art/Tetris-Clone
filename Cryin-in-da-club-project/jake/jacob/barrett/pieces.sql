CREATE TABLE pieces (
    id INT,
    name VARCHAR(30),
    color VARCHAR(10),
    sequence VARCHAR(9)
);

--initial blocks. will expand if a 4 X 4 grid is used
INSERT INTO pieces (id, name, color, sequence)
VALUES
(1, 'Line Block', 'Blue', 010010010),
(2, 'Line Block', 'Red', 020020020),
(3, 'Square Block', 'Blue', 110110000),
(4, 'Square Block', 'Red', 220220000),
(5, 'L Block', 'Blue', 010010011),
(6, 'L Block', 'Red', 020020022),
(7, 'T Block', 'Blue', 010111000),
(8, 'T Block', 'Red', 020222000),
(9, 'J Block', 'Blue', 010010110),
(10, 'J Block', 'Red', 020020220),
(11, 'Z Block', 'Blue', 110011000),
(12, 'Z Block', 'Red', 220022000),
(13, 'S Block', 'Blue', 011110000),
(14, 'S Block', 'Red', 022220000);



