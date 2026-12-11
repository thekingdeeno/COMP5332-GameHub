PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS moderation_actions;
DROP TABLE IF EXISTS reports;
DROP TABLE IF EXISTS game_requests;
DROP TABLE IF EXISTS forum_posts;
DROP TABLE IF EXISTS forums;
DROP TABLE IF EXISTS messages;
DROP TABLE IF EXISTS rankings;
DROP TABLE IF EXISTS reviews;
DROP TABLE IF EXISTS collections;
DROP TABLE IF EXISTS friend_list_entries;
DROP TABLE IF EXISTS friend_lists;
DROP TABLE IF EXISTS games;
DROP TABLE IF EXISTS profiles;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS roles;

PRAGMA foreign_keys = ON;

CREATE TABLE roles (
    role_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL UNIQUE,
    description TEXT
);

CREATE TABLE users (
    user_id           INTEGER PRIMARY KEY AUTOINCREMENT,
    username          TEXT    NOT NULL UNIQUE,
    email             TEXT    NOT NULL UNIQUE,
    password_hash     TEXT    NOT NULL,
    role              TEXT    NOT NULL DEFAULT 'user' roles('name') ON UPDATE CASCADE,
    account_status    TEXT    NOT NULL DEFAULT 'active',
    created_at        TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    reviewer_verified INTEGER
);

CREATE TABLE profiles (
    profile_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER NOT NULL UNIQUE REFERENCES users(user_id),
    bio         TEXT,
    avatar_url  TEXT,
    visibility  TEXT    NOT NULL DEFAULT 'public'
);