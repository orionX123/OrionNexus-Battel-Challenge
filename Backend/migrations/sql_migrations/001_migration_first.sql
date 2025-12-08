


CREATE TABLE IF NOT EXISTS users (
    id VARCHAR(36) PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    google_id VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    picture TEXT,
    given_name VARCHAR(100),
    family_name VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
);

CREATE INDEX idx_users_email ON users(email);



CREATE TABLE IF NOT EXISTS full_match_configs (
    id SERIAL PRIMARY KEY,

    -- Match Info
    match_type VARCHAR(20) NOT NULL 
        CHECK (match_type IN ('solo', 'duo', 'squad')),

    map_name VARCHAR(50) NOT NULL,          -- e.g., Bermuda
    map_image TEXT NOT NULL,                -- Stores image URL or base64 string
    -- Entry & Reward
    entry_fee DECIMAL(10,2) NOT NULL,
    per_kill_reward DECIMAL(10,2) NOT NULL,
    -- Match Schedule
    match_slots TIMESTAMP[] NOT NULL,       -- Array of match times
    -- Status
    is_active BOOLEAN DEFAULT TRUE,
    -- Always Custom Room
    is_custom_room BOOLEAN NOT NULL DEFAULT TRUE,
    room_id VARCHAR(50) NOT NULL,
    room_password VARCHAR(50) NOT NULL,
    -- Admin who created it
    created_by INTEGER REFERENCES admins(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);




-- CREATE TABLE IF NOT EXISTS clash_squad_rooms (
--     id SERIAL PRIMARY KEY,

--     -- Room Identifiers
--     room_uid VARCHAR(100) UNIQUE NOT NULL,     -- Firebase doc ID or UUID
--     creator_id VARCHAR(100) NOT NULL,
--     creator_name VARCHAR(100) NOT NULL,
--     creator_photo TEXT,

--     -- Room Settings
--     room_type VARCHAR(20) NOT NULL CHECK (room_type IN ('Custom Room', 'Lone Wolf')),
--     team_mode VARCHAR(10) NOT NULL CHECK (team_mode IN ('1v1', '2v2', '3v3', '4v4')),

--     throwable_limit BOOLEAN NOT NULL,          -- Yes = TRUE, No = FALSE
--     character_skill BOOLEAN NOT NULL,
--     headshot_mode BOOLEAN NOT NULL,
--     gun_attributes BOOLEAN NOT NULL,

--     rounds INTEGER NOT NULL CHECK (rounds IN (7, 13)),
--     coin INTEGER NOT NULL,

--     room_maker VARCHAR(20) NOT NULL CHECK (room_maker IN ('Me', 'Opponent')),

--     password VARCHAR(50),

--     -- Status
--     status VARCHAR(20) NOT NULL CHECK (status IN ('waiting', 'full', 'started', 'finished')),

--     -- Winner Information
--     winner_team VARCHAR(10) CHECK (winner_team IN ('team1', 'team2')),
--     winning_points INTEGER,

--     -- Timestamps
--     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
--     started_at TIMESTAMP,
--     finished_at TIMESTAMP,

--     -- Extra
--     is_deleted BOOLEAN DEFAULT FALSE,
--     reported BOOLEAN DEFAULT FALSE
-- );























