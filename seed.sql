-- Seed roles first: user.role references roles.name
INSERT INTO roles (name, description) VALUES
    ('user',      'Standard registered user'),
    ('moderator', 'Can moderate content and users');

-- Seed a single test user. Password is "password" (hash below).
INSERT INTO user (username, email, password_hash, role, account_status, reviewer_verified)
VALUES (
    'testuser',
    'testuser@gamehub.com',
    'f9f74129a1ff25fb78efca98fad272cf$3b848b08ef26ea3a63b17b3edb187286e12c468a90e1802183a274fe9794072ef88e4556de3b124743ec27a8ded070a115969cdcd1707b27b4639298ac9dd212',
    'moderator',
    'active',
    NULL
);
-- Every user has a profile row (signup creates one automatically)
INSERT INTO profile (user_id, bio, avatar_url, visibility)
SELECT user_id, 'Test account for GameHub.', '', 'public' FROM user WHERE username = 'testuser';

--inserting appropriate statuses
INSERT INTO friendship_statuses (name) VALUES
    ('pending'),
    ('accepted');


-- Seed games (platform = primary platform, storefront_url NULL when not sold on Steam)
INSERT INTO game (title, description, genre, platform, release_date, developer, publisher, storefront_url) VALUES
    ('Elden Ring',
     'An open-world action RPG set in the Lands Between, created by Hidetaka Miyazaki and George R. R. Martin.',
     'Action RPG', 'PC', '2022-02-25', 'FromSoftware', 'Bandai Namco Entertainment',
     'https://store.steampowered.com/app/1245620'),
    ('Dark Souls III',
     'The final chapter of the Dark Souls trilogy: punishing, atmospheric combat across a crumbling kingdom.',
     'Action RPG', 'PC', '2016-04-12', 'FromSoftware', 'Bandai Namco Entertainment',
     'https://store.steampowered.com/app/374320'),
    ('Baldur''s Gate 3',
     'A party-based RPG built on Dungeons & Dragons rules, with deep choices and consequences.',
     'RPG', 'PC', '2023-08-03', 'Larian Studios', 'Larian Studios',
     'https://store.steampowered.com/app/1086940'),
    ('The Witcher 3: Wild Hunt',
     'Play as monster hunter Geralt of Rivia in a vast open world full of contracts, politics and war.',
     'Action RPG', 'PC', '2015-05-19', 'CD Projekt Red', 'CD Projekt',
     'https://store.steampowered.com/app/292030'),
    ('Cyberpunk 2077',
     'An open-world RPG set in Night City, a megalopolis obsessed with power, glamour and body modification.',
     'Action RPG', 'PC', '2020-12-10', 'CD Projekt Red', 'CD Projekt',
     'https://store.steampowered.com/app/1091500'),
    ('Disco Elysium',
     'A groundbreaking detective RPG where your skills and thoughts shape the story. Dialogue-driven, no combat.',
     'RPG', 'PC', '2019-10-15', 'ZA/UM', 'ZA/UM',
     'https://store.steampowered.com/app/632470'),
    ('Hades',
     'A rogue-like dungeon crawler where you defy the god of the dead as the prince of the Underworld.',
     'Roguelike', 'PC', '2020-09-17', 'Supergiant Games', 'Supergiant Games',
     'https://store.steampowered.com/app/1145360'),
    ('Hollow Knight',
     'A hand-drawn action-adventure through a vast, ruined insect kingdom of bugs and heroes.',
     'Metroidvania', 'PC', '2017-02-24', 'Team Cherry', 'Team Cherry',
     'https://store.steampowered.com/app/367520'),
    ('Celeste',
     'Help Madeline climb Celeste Mountain in a tight, heartfelt precision platformer.',
     'Platformer', 'PC', '2018-01-25', 'Maddy Makes Games', 'Maddy Makes Games',
     'https://store.steampowered.com/app/504230'),
    ('Stardew Valley',
     'Inherit a run-down farm and build a new life: grow crops, raise animals, mine caves and meet the townsfolk.',
     'Simulation', 'PC', '2016-02-26', 'ConcernedApe', 'ConcernedApe',
     'https://store.steampowered.com/app/413150'),
    ('Terraria',
     'Dig, fight, explore and build in a 2D sandbox world with hundreds of items and bosses.',
     'Sandbox', 'PC', '2011-05-16', 'Re-Logic', 'Re-Logic',
     'https://store.steampowered.com/app/105600'),
    ('Portal 2',
     'A first-person puzzle game built around portals, with sharp writing and cooperative play.',
     'Puzzle', 'PC', '2011-04-19', 'Valve', 'Valve',
     'https://store.steampowered.com/app/620'),
    ('Balatro',
     'A poker-inspired roguelike deck builder where jokers and scoring combos break the rules of the game.',
     'Roguelike', 'PC', '2024-02-20', 'LocalThunk', 'Playstack',
     'https://store.steampowered.com/app/2379780'),
    ('The Legend of Zelda: Breath of the Wild',
     'Explore the ruins of Hyrule in an open-air adventure where almost anything can be climbed, cooked or combined.',
     'Action-Adventure', 'Nintendo Switch', '2017-03-03', 'Nintendo EPD', 'Nintendo',
     NULL),
    ('The Legend of Zelda: Tears of the Kingdom',
     'Link takes to the skies and caves beneath Hyrule, building vehicles and gadgets with new abilities.',
     'Action-Adventure', 'Nintendo Switch', '2023-05-12', 'Nintendo EPD', 'Nintendo',
     NULL),
    ('Mario Kart 8 Deluxe',
     'The definitive Mario Kart: 48 tracks, anti-gravity racing and local or online multiplayer.',
     'Racing', 'Nintendo Switch', '2017-04-28', 'Nintendo EPD', 'Nintendo',
     NULL);


-- ---------------------------------------------------------------
-- Sample players and per-game rankings
-- Players reuse testuser's password hash, so they share its password.
-- ---------------------------------------------------------------
INSERT INTO user (username, email, password_hash, role, account_status)
SELECT name, name || '@gamehub.com', password_hash, 'user', 'active'
FROM (SELECT 'nova' AS name UNION ALL SELECT 'pixel' UNION ALL SELECT 'ember'
      UNION ALL SELECT 'rogue' UNION ALL SELECT 'sage'),
     (SELECT password_hash FROM user WHERE username = 'testuser');

INSERT INTO profile (user_id, bio, avatar_url, visibility)
SELECT user_id, 'Sample GameHub player.', '', 'public'
FROM user WHERE username IN ('nova', 'pixel', 'ember', 'rogue', 'sage');

-- (player, game title, score, verification status)
INSERT INTO ranking (user_id, game_id, score, verification_status)
SELECT u.user_id, g.game_id, r.score, r.status
FROM (
    SELECT 'nova' AS player, 'Elden Ring' AS title, 9800 AS score, 'verified' AS status
    UNION ALL SELECT 'pixel',    'Elden Ring', 9100, 'verified'
    UNION ALL SELECT 'ember',    'Elden Ring', 8450, 'pending'
    UNION ALL SELECT 'testuser', 'Elden Ring', 7600, 'verified'
    UNION ALL SELECT 'rogue',    'Elden Ring', 6200, NULL
    UNION ALL SELECT 'sage',     'Hades',       9950, 'verified'
    UNION ALL SELECT 'nova',     'Hades',       9400, 'verified'
    UNION ALL SELECT 'testuser', 'Hades',       8800, 'pending'
    UNION ALL SELECT 'ember',    'Hades',       7300, NULL
    UNION ALL SELECT 'pixel',    'Celeste',     5200, 'verified'
    UNION ALL SELECT 'rogue',    'Celeste',     4800, 'verified'
    UNION ALL SELECT 'sage',     'Celeste',     4100, 'pending'
    UNION ALL SELECT 'nova',     'Balatro',     120000, 'verified'
    UNION ALL SELECT 'testuser', 'Balatro',     87500,  'verified'
    UNION ALL SELECT 'pixel',    'Balatro',     54000,  NULL
    UNION ALL SELECT 'ember',    'Mario Kart 8 Deluxe', 3100, 'verified'
    UNION ALL SELECT 'sage',     'Mario Kart 8 Deluxe', 2950, 'verified'
    UNION ALL SELECT 'rogue',    'Mario Kart 8 Deluxe', 2400, 'pending'
) AS r
JOIN user u ON u.username = r.player
JOIN game g ON g.title = r.title;
