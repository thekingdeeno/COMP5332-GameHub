-- Seed roles first: users.role references roles.name
INSERT INTO roles (name, description) VALUES
    ('user',      'Standard registered user'),
    ('moderator', 'Can moderate content and users'),
    ('admin',     'Full administrative access');

-- Seed a single test user (alice). Password is the hash below.
INSERT INTO users (username, email, password_hash, role, account_status, reviewer_verified)
VALUES (
    'testuser',
    'testuser@gamehub.com',
    'f9f74129a1ff25fb78efca98fad272cf$3b848b08ef26ea3a63b17b3edb187286e12c468a90e1802183a274fe9794072ef88e4556de3b124743ec27a8ded070a115969cdcd1707b27b4639298ac9dd212',
    'user',
    'active',
    NULL
);
--inserting appropriate statuses
INSERT INTO friendship_statuses (name) VALUES
    ('pending'),
    ('accepted');
