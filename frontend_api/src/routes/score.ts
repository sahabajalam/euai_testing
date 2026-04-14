/**
 * Express router — TypeScript multi-language coverage.
 *
 * DESIGNED TO TRIGGER:
 *   - AI-002 (llm_usage): imports `openai` and `@anthropic-ai/sdk`
 *   - AI-003 (decision_endpoint): `app.post("/score", ...)` calls the model
 *     with no human-review wrapper — mirrors the Python loan endpoint
 *   - AI-007 (no_audit_logging): no logger / audit call in the handler
 *   - AI-010 (no_override): no sibling /override or /appeal in this file
 */

import express, { Request, Response } from "express";
import OpenAI from "openai";
import Anthropic from "@anthropic-ai/sdk";

const app = express();
const openai = new OpenAI();
const anthropic = new Anthropic();

app.post("/score", async (req: Request, res: Response) => {
    const payload = req.body;
    const result = await openai.chat.completions.create({
        model: "gpt-4o",
        messages: [
            { role: "system", content: "You are a credit scorer." },
            { role: "user", content: JSON.stringify(payload) },
        ],
    });
    return res.json({ score: result.choices[0].message.content });
});

app.post("/summarize", async (req: Request, res: Response) => {
    const msg = await anthropic.messages.create({
        model: "claude-3-5-sonnet-latest",
        max_tokens: 1024,
        messages: [{ role: "user", content: req.body.text }],
    });
    return res.json({ summary: msg.content[0] });
});

export default app;
