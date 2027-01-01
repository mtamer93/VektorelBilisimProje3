CREATE DATABASE kutuphane
CHARACTER SET utf8mb4
COLLATE utf8mb4_turkish_ci;

USE kutuphane;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    role ENUM('admin', 'user') DEFAULT 'user',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    author VARCHAR(150) NOT NULL,
    isbn VARCHAR(30) UNIQUE,
    category VARCHAR(100),
    publisher VARCHAR(150),
    publication_year INT,
    total_stock INT DEFAULT 1,
    available_stock INT DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE loans (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    book_id INT NOT NULL,
    borrow_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    return_date DATETIME NULL,
    status ENUM('borrowed', 'returned') DEFAULT 'borrowed',

    FOREIGN KEY (user_id)
        REFERENCES users(id),

    FOREIGN KEY (book_id)
        REFERENCES books(id),

    INDEX idx_user_active (user_id, status)
);

INSERT INTO books
(name, author, isbn, category, publisher, publication_year,
 total_stock, available_stock)
VALUES
('Suç ve Ceza', 'Fyodor Dostoyevski',
 '9789750719387', 'Roman', 'Can Yayınları', 1866, 5, 5),

('1984', 'George Orwell',
 '9789750718533', 'Distopya', 'Can Yayınları', 1949, 4, 4),

('Kürk Mantolu Madonna', 'Sabahattin Ali',
 '9789753638029', 'Roman', 'Yapı Kredi Yayınları', 1943, 6, 6),

('Şeker Portakalı', 'Jose Mauro de Vasconcelos',
 '9789750726430', 'Roman', 'Can Yayınları', 1968, 3, 3),

('Simyacı', 'Paulo Coelho',
 '9789750726431', 'Roman', 'Can Yayınları', 1988, 4, 4);