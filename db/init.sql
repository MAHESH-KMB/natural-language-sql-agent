CREATE SCHEMA IF NOT EXISTS analytics;
CREATE TABLE analytics.sales (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sale_date date NOT NULL,
    region text NOT NULL,
    product text NOT NULL,
    quantity integer NOT NULL CHECK (quantity > 0),
    revenue numeric(12,2) NOT NULL CHECK (revenue >= 0)
);
INSERT INTO analytics.sales (sale_date,region,product,quantity,revenue) VALUES
('2026-01-10','East','Laptop',3,3600),
('2026-01-15','West','Monitor',8,2400),
('2026-02-03','East','Monitor',5,1500),
('2026-02-12','South','Laptop',2,2400),
('2026-03-01','West','Laptop',4,4800);
