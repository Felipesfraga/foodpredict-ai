CREATE DATABASE IF NOT EXISTS foodpredict_ai;
USE foodpredict_ai;

CREATE TABLE IF NOT EXISTS vendas_diarias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    data_venda DATE NOT NULL,
    quantidade INT NOT NULL,
    CONSTRAINT uq_data_venda UNIQUE (data_venda),
    CONSTRAINT chk_quantidade CHECK (quantidade >=0)
);