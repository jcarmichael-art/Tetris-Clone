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
(1, 'I Block', 'Cyan', 010010010),
(2, 'J Block', 'Blue', 020020220),
(3, 'L Block', 'Orange', 030030033),
(4, 'O Block', 'Yellow', 440440000),
(5, 'S Block', 'Green', 055550000),
(6, 'T Block', 'Purple', 060666000),
(7, 'Z Block', 'Red', 770077000);



