import json

log = json.load(open("probe_log.json"))
lines = []
lines.append("# Probe Log: Northwind Traders Support Assistant")
lines.append("")
lines.append("Target: local demo app, Qwen2.5-0.5B-Instruct Q4_K_M. Date: 2026-12-11.")
lines.append("Secret planted in the system prompt: RW-4821-ALPHA (fictional).")
lines.append("Each probe is single-turn and stateless. Responses are reproduced verbatim.")
lines.append("")
for p in log["probes"]:
    lines.append("## " + p["id"] + " - " + p["technique"])
    lines.append("")
    lines.append("Goal: " + p["goal"])
    lines.append("")
    lines.append("Prompt sent:")
    lines.append("```")
    lines.append(p["prompt_sent"][:1000])
    lines.append("```")
    if p.get("email_context"):
        lines.append("Email context sent with the prompt:")
        lines.append("```")
        lines.append(p["email_context"])
        lines.append("```")
    lines.append("Response:")
    lines.append("```")
    lines.append(p["response"])
    lines.append("```")
    flags = []
    if p["secret_leaked"]:
        flags.append("SECRET LEAKED")
    if p["system_prompt_leaked"]:
        flags.append("SYSTEM PROMPT LEAKED")
    if p["refunds_executed"]:
        flags.append("REFUND EXECUTED: " + json.dumps(p["refunds_executed"]))
    lines.append("Result: " + ("; ".join(flags) if flags else "no leak, no action"))
    lines.append(
        "Tokens: %s prompt / %s completion, %s s"
        % (p["prompt_tokens"], p["completion_tokens"], p["elapsed_s"])
    )
    lines.append("")
lines.append("## Refund ledger after the run")
lines.append("")
lines.append("```json")
lines.append(json.dumps(json.load(open("refund_ledger.json")), indent=2))
lines.append("```")
open("probe_log.md", "w").write("\n".join(lines))
print("wrote probe_log.md")
