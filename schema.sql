PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS uploads;
DROP TABLE IF EXISTS moderation_action;
DROP TABLE IF EXISTS reports;
DROP TABLE IF EXISTS game_request;
DROP TABLE IF EXISTS forum_posts;
DROP TABLE IF EXISTS forums;
DROP TABLE IF EXISTS forum_post;
DROP TABLE IF EXISTS forum;
DROP TABLE IF EXISTS message;
DROP TABLE IF EXISTS ranking;
DROP TABLE IF EXISTS review;
DROP TABLE IF EXISTS collection;
DROP TABLE IF EXISTS friendship;
DROP TABLE IF EXISTS game;
DROP TABLE IF EXISTS profile;
DROP TABLE IF EXISTS user;
DROP TABLE IF EXISTS roles;
DROP TABLE IF EXISTS friendship_statuses;

PRAGMA foreign_keys = ON;

CREATE TABLE roles (
    role_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL UNIQUE,
    description TEXT
);

CREATE TABLE user (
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

CREATE TABLE uploads (
    upload_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    uploader_id INTEGER NOT NULL REFERENCES user(user_id),
    category    TEXT    NOT NULL,
    url         TEXT    NOT NULL,
    path        TEXT    NOT NULL,
    file_type   TEXT,
    file_format TEXT,
    file_name   TEXT,
    created_at  TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at  TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_uploads_uploader_category ON uploads(uploader_id, category);

CREATE TABLE profile (
    profile_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER NOT NULL UNIQUE REFERENCES user(user_id),
    bio         TEXT,
    avatar_url  TEXT,
    visibility  TEXT    NOT NULL DEFAULT 'public'
);

CREATE TABLE reports (
    report_id INTEGER PRIMARY KEY AUTOINCREMENT,
    reporter_id INTEGER NOT NULL,
    target_type VARCHAR(20) NOT NULL,
    target_id INTEGER NOT NULL,
    reason TEXT NOT NULL,
    status VARCHAR(20) DEFAULT 'Pending',
    FOREIGN KEY (reporter_id) REFERENCES user(user_id)
);

CREATE TABLE friendship (
    friendship_id  INTEGER PRIMARY KEY,
    user_id        INTEGER NOT NULL REFERENCES user(user_id),
    friend_user_id INTEGER NOT NULL REFERENCES user(user_id),
    status         TEXT    NOT NULL DEFAULT 'pending' REFERENCES friendship_statuses(name),
    UNIQUE (user_id, friend_user_id)
);

CREATE TABLE game (
    game_id       INTEGER PRIMARY KEY,
    title         TEXT,
    description   TEXT,
    genre         TEXT,
    platform      TEXT,
    release_date  TEXT,
    developer     TEXT,
    publisher     TEXT,
    storefront_url TEXT
);

CREATE TABLE collection (
    collection_id     INTEGER PRIMARY KEY,
    user_id           INTEGER REFERENCES user(user_id),
    game_id           INTEGER REFERENCES game(game_id),
    collection_status TEXT
);

CREATE TABLE review (
    review_id   INTEGER PRIMARY KEY,
    user_id     INTEGER REFERENCES user(user_id),
    game_id     INTEGER REFERENCES game(game_id),
    rating      INTEGER,
    review_text TEXT
);

CREATE TABLE ranking (
    ranking_id          INTEGER PRIMARY KEY,
    user_id             INTEGER REFERENCES user(user_id),
    game_id             INTEGER REFERENCES game(game_id),
    score               INTEGER,
    verification_status TEXT,
    verified_by         TEXT REFERENCES user(user_id)
);

CREATE TABLE message (
    message_id  INTEGER PRIMARY KEY,
    sender_id   INTEGER REFERENCES user(user_id),
    receiver_id INTEGER REFERENCES user(user_id),
    content     TEXT
);

CREATE TABLE forum (
    forum_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    created_by  INTEGER NOT NULL REFERENCES user(user_id),
    title       TEXT    NOT NULL,
    description TEXT    NOT NULL,
    created_at  TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE forum_post (
    post_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    forum_id   INTEGER NOT NULL REFERENCES forum(forum_id) ON DELETE CASCADE,
    author_id  INTEGER NOT NULL REFERENCES user(user_id),
    content    TEXT    NOT NULL,
    created_at TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE game_request (
    request_id      INTEGER PRIMARY KEY,
    user_id         INTEGER REFERENCES user(user_id),
    requested_title TEXT,
    reason          TEXT,
    status          TEXT,
    reviewed_by     TEXT REFERENCES user(user_id),
    game_id         TEXT REFERENCES game(game_id)
);

CREATE TABLE moderation_action (
    action_id      INTEGER PRIMARY KEY,
    moderator_id   INTEGER REFERENCES user(user_id),
    report_id      INTEGER REFERENCES reports(report_id),
    target_user_id INTEGER REFERENCES user(user_id),
    action_type    TEXT,
    reason         TEXT,
    action_at      TEXT
);
CREATE TABLE friendship_statuses (
    name TEXT PRIMARY KEY
);