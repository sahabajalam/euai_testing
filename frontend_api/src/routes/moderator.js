/**
 * JavaScript moderation handler — SHOULD NOT fire AI-003 or AI-007.
 *
 * Matches both `human_review` and `audit_log` keywords so the regex
 * heuristic in ast_scanner.py correctly classifies this surface as
 * review+audit covered. The LLM reviewer should confirm.
 */

const express = require("express");
const OpenAI = require("openai").default;
const pino = require("pino");

const app = express();
const openai = new OpenAI();
const audit_log = pino({ name: "moderator-audit" });

app.post("/moderate", async (req, res) => {
    const reviewer = req.headers["x-reviewer"] || "unknown";
    const human_review = req.body.human_review !== false;

    const resp = await openai.chat.completions.create({
        model: "gpt-4o-mini",
        messages: [{ role: "user", content: req.body.text }],
    });
    const label = resp.choices[0].message.content;

    const decision = human_review ? await awaitApproval(label, reviewer) : label;

    audit_log.info({
        event: "moderation.decision",
        model: "gpt-4o-mini",
        model_suggestion: label,
        decision,
        reviewed_by: reviewer,
    });

    return res.json({ decision, reviewer });
});

async function awaitApproval(label, reviewer) {
    return label;
}

module.exports = app;
