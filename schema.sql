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
DROP TABLE IF EXISTS games;
DROP TABLE IF EXISTS profiles;
DROP TABLE IF EXISTS friendships;
DROP TABLE IF EXISTS friendship_statuses;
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
    role              TEXT    NOT NULL DEFAULT 'user',
    account_status    TEXT    NOT NULL DEFAULT 'active',
    created_at        TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    reviewer_verified INTEGER,
    FOREIGN KEY (role) REFERENCES roles(name) ON UPDATE CASCADE
);
--for storing pending and accepted into the friendship table
CREATE TABLE friendship_statuses (
    name     TEXT NOT NULL PRIMARY KEY 
);

CREATE TABLE friendships (
    friendship_id    INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    user_id          INTEGER NOT NULL REFERENCES users(user_id),
    friend_user_id   INTEGER NOT NULL REFERENCES users(user_id),
    status           TEXT NOT NULL    REFERENCES friendship_statuses(name),
    --makes sure u cant send 2 friend requests
    UNIQUE          (user_id, friend_user_id),
    --makes sure u cant send to urself
    CHECK           (user_id <> friend_user_id)
);

CREATE TABLE messages (
    message_id      INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    sender_id       INTEGER NOT NULL REFERENCES users(user_id),
    receiver_id     INTEGER NOT NULL REFERENCES users(user_id),
    content         TEXT  NOT NULL
);

CREATE TABLE profiles (
    profile_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER NOT NULL UNIQUE REFERENCES users(user_id),
    bio         TEXT,
    avatar_url  TEXT,
    visibility  TEXT    NOT NULL DEFAULT 'public'
);
CREATE TABLE forums (
    forum_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    created_by  INTEGER NOT NULL REFERENCES users(user_id),
    title       TEXT    NOT NULL,
    description TEXT    NOT NULL,
    created_at  TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE forum_posts (
    post_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    forum_id   INTEGER NOT NULL REFERENCES forums(forum_id) ON DELETE CASCADE,
    author_id  INTEGER NOT NULL REFERENCES users(user_id),
    content    TEXT    NOT NULL,
    created_at TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);