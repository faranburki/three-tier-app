CREATE TABLE IF NOT EXISTS tasks (
  id SERIAL PRIMARY KEY,
  title VARCHAR(255) NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);
INSERT INTO tasks (title) VALUES ('Set up Jenkins on EC2'), ('Write Selenium tests');
