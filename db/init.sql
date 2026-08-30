CREATE TABLE entities (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    date DATE NOT NULL,
    name TEXT NOT NULL,
    description TEXT
);

CREATE INDEX idx_entities_date ON entities(date);