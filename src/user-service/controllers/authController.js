const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");

const env = require("../config/env");
const userStore = require("../models/userStore");

function sanitizeUser(user) {
  return {
    id: user.id,
    name: user.name,
    email: user.email,
    role: user.role,
    createdAt: user.createdAt,
  };
}

function createToken(user) {
  return jwt.sign(
    {
      sub: user.id,
      email: user.email,
      role: user.role,
    },
    env.jwtSecret,
    { expiresIn: env.jwtExpiresIn }
  );
}

async function register(req, res, next) {
  try {
    const { name, email, password, role = "customer" } = req.body;
    const normalizedEmail = email.toLowerCase();

    if (userStore.findByEmail(normalizedEmail)) {
      return res.status(409).json({ message: "A user with this email already exists." });
    }

    const passwordHash = await bcrypt.hash(password, 12);
    const user = userStore.create({
      name,
      email: normalizedEmail,
      passwordHash,
      role,
    });

    return res.status(201).json({
      message: "User registered successfully.",
      user: sanitizeUser(user),
    });
  } catch (error) {
    return next(error);
  }
}

async function login(req, res, next) {
  try {
    const { email, password } = req.body;
    const user = userStore.findByEmail(email.toLowerCase());

    if (!user) {
      return res.status(401).json({ message: "Invalid email or password." });
    }

    const passwordMatches = await bcrypt.compare(password, user.passwordHash);
    if (!passwordMatches) {
      return res.status(401).json({ message: "Invalid email or password." });
    }

    return res.status(200).json({
      message: "Login successful.",
      accessToken: createToken(user),
      tokenType: "Bearer",
      user: sanitizeUser(user),
    });
  } catch (error) {
    return next(error);
  }
}

function profile(req, res) {
  return res.status(200).json({
    user: sanitizeUser(req.user),
  });
}

function getUsers(req, res) {
  return res.status(200).json({
    users: userStore.findAll().map(sanitizeUser),
  });
}

module.exports = {
  register,
  login,
  profile,
  getUsers,
};
