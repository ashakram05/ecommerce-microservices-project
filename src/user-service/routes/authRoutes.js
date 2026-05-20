const express = require("express");
const { body } = require("express-validator");

const authController = require("../controllers/authController");
const { authenticate } = require("../middleware/authMiddleware");
const { validateRequest } = require("../middleware/validationMiddleware");

const router = express.Router();

const registerValidation = [
  body("name")
    .trim()
    .isLength({ min: 2, max: 100 })
    .withMessage("Name must be between 2 and 100 characters."),
  body("email").trim().isEmail().withMessage("A valid email address is required.").normalizeEmail(),
  body("password")
    .isLength({ min: 6, max: 128 })
    .withMessage("Password must be between 6 and 128 characters."),
  body("role")
    .optional()
    .trim()
    .isLength({ min: 2, max: 50 })
    .withMessage("Role must be between 2 and 50 characters."),
];

const loginValidation = [
  body("email").trim().isEmail().withMessage("A valid email address is required.").normalizeEmail(),
  body("password").notEmpty().withMessage("Password is required."),
];

router.post("/register", registerValidation, validateRequest, authController.register);
router.post("/login", loginValidation, validateRequest, authController.login);
router.get("/profile", authenticate, authController.profile);
router.get("/", authenticate, authController.getUsers);

module.exports = router;
