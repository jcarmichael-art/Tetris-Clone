CREATE TABLE pieces (
    id INT,
    name VARCHAR(30),
    color VARCHAR(10),
    sequence VARCHAR(9)
);

--initial blocks. will expand if a 4 X 4 grid is used
INSERT INTO pieces (id, name, color, sequence)
VALUES
(1, 'Line Block', 'Blue', 100100100),
(2, 'Line Block', 'Red', 200200200),
(3, 'Square Block', 'Blue', 110110000),
(4, 'Square Block', 'Red', 220220000),
(5, 'L Block', 'Blue', 000100110),
(6, 'L Block', 'Red', 000200220),
(7, 'T Block', 'Blue', 010111000),
(8, 'T Block', 'Red', 020222000);



