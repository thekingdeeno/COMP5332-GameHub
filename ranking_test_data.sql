INSERT INTO user (user_id, username, email, role, account_status)
VALUES
    (1, 'PlayerOne', 'player1@example.com', 'user', 'active'),
    (2, 'PlayerTwo', 'player2@example.com', 'user', 'active'),
    (3, 'PlayerThree', 'player3@example.com', 'user', 'active');

INSERT INTO game (game_id, title, genre, platform)
VALUES
    (1, 'Test Racing Game', 'Racing', 'PC'),
    (2, 'Another Game', 'Strategy', 'PC');

INSERT INTO ranking (ranking_id, user_id, game_id, score, verification_status)
VALUES
    (1, 1, 1, 750, 'pending'),
    (2, 2, 1, 1200, 'pending'),
    (3, 3, 1, 950, 'pending');