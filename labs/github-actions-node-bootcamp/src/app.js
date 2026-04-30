export function buildGreeting(name = "DevOps learner") {
  const cleanName = String(name).trim() || "DevOps learner";
  return `Hello, ${cleanName}. Your pipeline is ready.`;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  console.log(buildGreeting(process.env.LEARNER_NAME));
}

