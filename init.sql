CREATE SCHEMA IF NOT EXISTS AMongoAASPostgres;

CREATE TABLE AMongoAASPostgres.deployment (
    id UUID PRIMARY KEY DEFAULT uuidv7(),
    db_name VARCHAR NOT NULL,
    status VARCHAR NOT NULL,
    username VARCHAR NOT NULL,
    creation_time TIMESTAMPTZ NOT NULL DEFAULT NOW()
);