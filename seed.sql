-- Seed roles first: users.role references roles.name
INSERT INTO roles (name, description) VALUES
    ('user',      'Standard registered user'),
    ('moderator', 'Can moderate content and users'),
    ('admin',     'Full administrative access');

-- Seed a single test user (alice). Password is the hash below.
INSERT INTO users (username, email, password_hash, role, account_status, reviewer_verified)
VALUES (
    'alice',
    'alice@example.com',
    'scrypt:32768:8:1$LDYTXl0ACroE3Xyd$91b15465fde0d1580951056951516e95a8038dd7f2af36a4358de220f51c62d878b2eb5dc6f78f0437ff66ab0ae534743c9bc0f8aa3bbf45be9a3010259b23f3',
    'user',
    'active',
    NULL
);
