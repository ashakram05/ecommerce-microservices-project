require("dotenv").config();

const env = {
  nodeEnv: process.env.NODE_ENV || "development",
  serviceName: process.env.SERVICE_NAME || "user-service",
  serviceVersion: process.env.SERVICE_VERSION || "1.0.0",
  port: Number.parseInt(process.env.PORT || "8001", 10),
  jwtSecret: process.env.JWT_SECRET || "change-this-development-secret",
  jwtExpiresIn: process.env.JWT_EXPIRES_IN || "1h",
  corsOrigin: process.env.CORS_ORIGIN || "*",
};

if (env.nodeEnv === "production" && env.jwtSecret === "change-this-development-secret") {
  console.warn("JWT_SECRET is using the development default. Set a strong secret in production.");
}

module.exports = env;
