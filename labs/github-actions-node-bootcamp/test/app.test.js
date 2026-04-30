import test from "node:test";
import assert from "node:assert/strict";
import { buildGreeting } from "../src/app.js";

test("buildGreeting includes the learner name", () => {
  assert.equal(buildGreeting("Boris"), "Hello, Boris. Your pipeline is ready.");
});

test("buildGreeting falls back when input is blank", () => {
  assert.equal(buildGreeting("   "), "Hello, DevOps learner. Your pipeline is ready.");
});

