const crypto = require("crypto");

const usersById = new Map();
const usersByEmail = new Map();

function create({ name, email, passwordHash, role }) {
  const user = {
    id: crypto.randomUUID(),
    name,
    email,
    passwordHash,
    role,
    createdAt: new Date().toISOString(),
  };

  usersById.set(user.id, user);
  usersByEmail.set(user.email, user);

  return user;
}

function findByEmail(email) {
  return usersByEmail.get(email);
}

function findById(id) {
  return usersById.get(id);
}

function findAll() {
  return Array.from(usersById.values());
}

module.exports = {
  create,
  findAll,
  findByEmail,
  findById,
};
