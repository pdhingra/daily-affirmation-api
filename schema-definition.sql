-- Database Schema Definition for Daily Affirmation App

-- 1. Create Role (User)
-- Note: You might need superuser privileges to run these commands.
-- We check if the user exists to avoid errors on re-runs, though standard SQL doesn't have "CREATE USER IF NOT EXISTS" easily without a block.
-- For simplicity in this script, we assume a fresh run or manual handling of user creation if it fails.
DO
$do$
BEGIN
   IF NOT EXISTS (
      SELECT FROM pg_catalog.pg_roles
      WHERE  rolname = 'da_user') THEN

      CREATE USER da_user WITH PASSWORD 'change_me_please';
   END IF;
END
$do$;

-- 2. Create Database
-- Note: CREATE DATABASE cannot run inside a transaction block.
-- You should run this command separately if executing the whole script at once isn't supported by your client.
-- CREATE DATABASE daily_affirmation_db;

-- 3. Grant Permissions
-- Grant privilege to create schemas and objects in the database
-- (Must be run while connected to daily_affirmation_db or as superuser)
-- GRANT ALL PRIVILEGES ON DATABASE daily_affirmation_db TO da_user;
-- GRANT CREATE ON SCHEMA public TO da_user;


-- ========================================================
-- The following commands should be run AFTER connecting to 
-- the 'daily_affirmation_db' database.
-- ========================================================

-- Enable UUID extension if not already enabled
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 4. Create Table 'affirmation'
CREATE TABLE IF NOT EXISTS affirmation (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    content TEXT NOT NULL,
    tags TEXT[], -- Array of text for tags
    last_updated TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 5. Create Index for Tag Search
-- GIN index is efficient for array containment queries (e.g., tags @> ARRAY['motivation'])
CREATE INDEX IF NOT EXISTS idx_affirmation_tags ON affirmation USING GIN (tags);

-- 6. Grant Table Permissions to da_user
GRANT ALL PRIVILEGES ON TABLE affirmation TO da_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO da_user;

-- Example Insert
-- INSERT INTO affirmation (content, tags) VALUES ('You are doing great!', ARRAY['motivation', 'positivity']);

-- Example Query by Tag
-- SELECT * FROM affirmation WHERE tags @> ARRAY['motivation'];
