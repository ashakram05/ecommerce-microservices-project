const jwt = require("jsonwebtoken");

const env = require("../config/env");
const userStore = require("../models/userStore");

function authenticate(req, res, next) {
  const authorization = req.headers.authorization || "";
  const [scheme, token] = authorization.split(" ");

  if (scheme !== "Bearer" || !token) {
    return res.status(401).json({ message: "Missing or invalid authorization header." });
  }

  try {
    const payload = jwt.verify(token, env.jwtSecret);
    const user = userStore.findById(payload.sub);

    if (!user) {
      return res.status(401).json({ message: "Token user no longer exists." });
    }

    req.user = user;
    return next();
  } catch (error) {
    return res.status(401).json({ message: "Invalid or expired token." });
  }
}

module.exports = {
  authenticate,
};
