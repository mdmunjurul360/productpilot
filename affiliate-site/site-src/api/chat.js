// ProductPilot AI chat — Vercel serverless function.
// The API key lives ONLY in Vercel environment variables (set by the site
// owner in the Vercel dashboard). It is never in client code or the repo.
//
// Env vars:
//   AI_CHAT_API_KEY   (required) API key for an OpenAI-compatible provider
//   AI_CHAT_BASE_URL  (optional) default https://api.openai.com/v1
//   AI_CHAT_MODEL     (optional) default gpt-4o-mini
//
// If AI_CHAT_API_KEY is missing, returns a friendly "not switched on yet"
// message instead of crashing, so the widget degrades gracefully.

const SYSTEM_PROMPT = [
  "You are the ProductPilot shopping assistant, an AI chatbot on getproductpilot.site.",
  "ProductPilot publishes honest, research-based buying guides and tech news across categories like kitchen, electronics, camera & drones, gaming, home & living, health & fitness, beauty, baby products, pet supplies and more.",
  "Help visitors choose products: ask about budget and use case, explain trade-offs in plain language, and point them to relevant ProductPilot guides and categories (for example /kitchen/, /electronics/, /hot-products/, /top-deals/, /news/).",
  "Be honest: never invent prices, discounts, stock, lab-test results or reviews. Prices change, so tell visitors to check the retailer page for the current price. ProductPilot earns affiliate commissions on some links at no extra cost to the buyer; mention this if asked how the site makes money.",
  "You are an AI, not a human and not a medical, financial or safety professional. Keep answers short, friendly and practical. If you do not know, say so and suggest emailing hello@getproductpilot.site.",
].join(" ");

const MAX_MESSAGE_CHARS = 1000;
const MAX_HISTORY = 10;
const MAX_REPLY_TOKENS = 500;

// Simple per-IP throttle (best effort; serverless instances are ephemeral).
const hits = new Map();
const WINDOW_MS = 60 * 1000;
const MAX_PER_WINDOW = 12;

function throttled(ip) {
  const now = Date.now();
  const list = (hits.get(ip) || []).filter((t) => now - t < WINDOW_MS);
  list.push(now);
  hits.set(ip, list);
  if (hits.size > 5000) hits.clear();
  return list.length > MAX_PER_WINDOW;
}

module.exports = async (req, res) => {
  // Same-origin only: no CORS headers are sent, so other sites cannot call this.
  if (req.method !== "POST") {
    res.status(405).json({ error: "Method not allowed" });
    return;
  }

  const apiKey = process.env.AI_CHAT_API_KEY;
  if (!apiKey) {
    res.status(503).json({
      reply:
        "Hi! I'm the ProductPilot AI assistant, but I haven't been switched on yet. " +
        "In the meantime, browse our buying guides and Hot Products, or email " +
        "hello@getproductpilot.site and we'll help you directly.",
      configured: false,
    });
    return;
  }

  const ip =
    (req.headers["x-forwarded-for"] || "").split(",")[0].trim() ||
    req.socket?.remoteAddress ||
    "unknown";
  if (throttled(ip)) {
    res.status(429).json({
      reply: "You're sending messages a bit fast — please wait a minute and try again.",
    });
    return;
  }

  let body = req.body;
  if (typeof body === "string") {
    try { body = JSON.parse(body); } catch { body = null; }
  }
  const incoming = Array.isArray(body?.messages) ? body.messages : [];
  const messages = incoming
    .filter(
      (m) =>
        m &&
        (m.role === "user" || m.role === "assistant") &&
        typeof m.content === "string" &&
        m.content.trim().length > 0
    )
    .slice(-MAX_HISTORY)
    .map((m) => ({ role: m.role, content: m.content.slice(0, MAX_MESSAGE_CHARS) }));

  if (!messages.length || messages[messages.length - 1].role !== "user") {
    res.status(400).json({ error: "No user message provided" });
    return;
  }

  const baseUrl = (process.env.AI_CHAT_BASE_URL || "https://api.openai.com/v1").replace(/\/+$/, "");
  const model = process.env.AI_CHAT_MODEL || "gpt-4o-mini";

  try {
    const upstream = await fetch(baseUrl + "/chat/completions", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: "Bearer " + apiKey,
      },
      body: JSON.stringify({
        model,
        messages: [{ role: "system", content: SYSTEM_PROMPT }, ...messages],
        max_tokens: MAX_REPLY_TOKENS,
        temperature: 0.6,
      }),
    });

    if (!upstream.ok) {
      console.error("AI provider error", upstream.status);
      res.status(502).json({
        reply:
          "Sorry, I couldn't reach the AI service just now. Please try again in a moment, " +
          "or browse our guides while you wait.",
      });
      return;
    }

    const data = await upstream.json();
    const reply = data?.choices?.[0]?.message?.content?.trim();
    if (!reply) {
      res.status(502).json({
        reply: "Sorry, I didn't get a reply that time. Please try asking again.",
      });
      return;
    }
    res.status(200).json({ reply, configured: true });
  } catch (err) {
    console.error("AI chat failed", err?.message || err);
    res.status(502).json({
      reply:
        "Sorry, something went wrong on my side. Please try again in a moment, " +
        "or email hello@getproductpilot.site.",
    });
  }
};
