PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS moderation_action;
DROP TABLE IF EXISTS report;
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
    user_id           INTEGER PRIMARY KEY,
    username          TEXT UNIQUE,
    email             TEXT UNIQUE,
    password_hash     TEXT,
    role              TEXT    NOT NULL DEFAULT 'user' REFERENCES roles(name),
    account_status    TEXT,
    reviewer_verified TEXT
);

CREATE TABLE profile (
    profile_id INTEGER PRIMARY KEY,
    user_id    INTEGER UNIQUE REFERENCES user(user_id),
    bio        TEXT,
    avatar_url TEXT,
    visibility TEXT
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

CREATE TABLE report (
    report_id   INTEGER PRIMARY KEY,
    reporter_id INTEGER REFERENCES user(user_id),
    target_type TEXT,
    target_id   INTEGER,
    reason      TEXT,
    status      TEXT
);

CREATE TABLE moderation_action (
    action_id      INTEGER PRIMARY KEY,
    moderator_id   INTEGER REFERENCES user(user_id),
    report_id      TEXT REFERENCES report(report_id),
    target_user_id TEXT REFERENCES user(user_id),
    action_type    TEXT,
    reason         TEXT,
    action_at      TEXT
);
CREATE TABLE friendship_statuses (
    name TEXT PRIMARY KEY
);