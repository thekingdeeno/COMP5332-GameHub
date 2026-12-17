PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS ModerationAction;
DROP TABLE IF EXISTS Report;
DROP TABLE IF EXISTS GameRequest;
DROP TABLE IF EXISTS ForumPost;
DROP TABLE IF EXISTS Forum;
DROP TABLE IF EXISTS Message;
DROP TABLE IF EXISTS Ranking;
DROP TABLE IF EXISTS Review;
DROP TABLE IF EXISTS Collection;
DROP TABLE IF EXISTS Friendship;
DROP TABLE IF EXISTS Game;
DROP TABLE IF EXISTS Profile;
DROP TABLE IF EXISTS User;
DROP TABLE IF EXISTS Friendship_Statuses;

PRAGMA foreign_keys = ON;

CREATE TABLE User (
    UserID           INTEGER PRIMARY KEY,
    Username         TEXT UNIQUE,
    Email            TEXT UNIQUE,
    PasswordHash     TEXT,
    Role             TEXT,
    AccountStatus    TEXT,
    ReviewerVerified TEXT
);

CREATE TABLE Profile (
    ProfileID  INTEGER PRIMARY KEY,
    UserID     INTEGER UNIQUE REFERENCES User(UserID),
    Bio        TEXT,
    AvatarURL  TEXT,
    Visibility TEXT
);

CREATE TABLE Friendship (
    FriendshipID INTEGER PRIMARY KEY,
    UserID       INTEGER UNIQUE REFERENCES User(UserID),
    FriendUserID INTEGER UNIQUE,
    Status       TEXT
);

CREATE TABLE Game (
    GameID        INTEGER PRIMARY KEY,
    Title         TEXT,
    Description   TEXT,
    Genre         TEXT,
    Platform      TEXT,
    ReleaseDate   TEXT,
    Developer     TEXT,
    Publisher     TEXT,
    StorefrontURL TEXT
);

CREATE TABLE Collection (
    CollectionID     INTEGER PRIMARY KEY,
    UserID           INTEGER REFERENCES User(UserID),
    GameID           INTEGER REFERENCES Game(GameID),
    CollectionStatus TEXT
);

CREATE TABLE Review (
    ReviewID   INTEGER PRIMARY KEY,
    UserID     INTEGER REFERENCES User(UserID),
    GameID     INTEGER REFERENCES Game(GameID),
    Rating     INTEGER,
    ReviewText TEXT
);

CREATE TABLE Ranking (
    RankingID          INTEGER PRIMARY KEY,
    UserID             INTEGER REFERENCES User(UserID),
    GameID             INTEGER REFERENCES Game(GameID),
    Score              INTEGER,
    VerificationStatus TEXT,
    VerifiedBy         TEXT REFERENCES User(UserID)
);

CREATE TABLE Message (
    MessageID  INTEGER PRIMARY KEY,
    SenderID   INTEGER REFERENCES User(UserID),
    ReceiverID INTEGER REFERENCES User(UserID),
    Content    TEXT
);

CREATE TABLE Forum (
    ForumID     INTEGER PRIMARY KEY,
    CreatedBy   TEXT REFERENCES User(UserID),
    Title       TEXT,
    Description TEXT
);

CREATE TABLE ForumPost (
    PostID  INTEGER PRIMARY KEY,
    ForumID INTEGER REFERENCES Forum(ForumID),
    AuthorID INTEGER REFERENCES User(UserID),
    Content TEXT
);

CREATE TABLE GameRequest (
    RequestID      INTEGER PRIMARY KEY,
    UserID         INTEGER REFERENCES User(UserID),
    RequestedTitle TEXT,
    Reason         TEXT,
    Status         TEXT,
    ReviewedBy     TEXT REFERENCES User(UserID),
    GameID         TEXT REFERENCES Game(GameID)
);

CREATE TABLE Report (
    ReportID   INTEGER PRIMARY KEY,
    ReporterID INTEGER REFERENCES User(UserID),
    TargetType TEXT,
    TargetID   INTEGER,
    Reason     TEXT,
    Status     TEXT
);

CREATE TABLE ModerationAction (
    ActionID     INTEGER PRIMARY KEY,
    ModeratorID  INTEGER REFERENCES User(UserID),
    ReportID     TEXT REFERENCES Report(ReportID),
    TargetUserID TEXT REFERENCES User(UserID),
    ActionType   TEXT,
    Reason       TEXT,
    ActionAt     TEXT
);
CREATE TABLE Friendship_Statuses (
    Name TEXT PRIMARY KEY
);