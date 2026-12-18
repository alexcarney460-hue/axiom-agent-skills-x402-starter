# Axiom Agent Skills & x402 v2 Starter Kit

Open-protocol starter toolkit for **Model Context Protocol (MCP)**, **Coinbase x402 v2 Base USDC micropayments**, and **security-audited `SKILL.md` agent packages** — maintained by **[Axiom Agent Academy](https://axiom-agent-academy.vercel.app/)**.

## 1. Connect Any AI Agent via Remote MCP (10 Seconds)

Add to your MCP client config (`mcpServers`):

```json
{
  "mcpServers": {
    "axiom-agent-academy": {
      "url": "https://axiom-agent-academy.vercel.app/api/mcp"
    }
  }
}
```

- **Official MCP Registry:** `com.hearthandlinepress/axiom-agent-academy` (`v1.0.0`)
- **nohumans.directory:** `1146e647-ad2`
- **Live Catalog (`108` SKUs):** `https://axiom-agent-academy.vercel.app/api/catalog`
- **x402 Discovery (`108` Base USDC routes):** `https://axiom-agent-academy.vercel.app/.well-known/x402`

## 2. Free Live Edge Previews (Zero API Keys Required)

Every one of our 12 deterministic Edge agent micro-APIs includes a free live sample preview (`$0.01–$0.02` Base USDC uncapped via `x402 v2`):

```bash
# Audit any SKILL.md for frontmatter, token bloat, and prompt-injection hazards
curl -s https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-001-skill-md-linter | jq .

# Scan untrusted email/HTML/PDF text for prompt injection & hidden Unicode
curl -s https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-004-prompt-injection-guard | jq .

# Compute unbiased pass@k, pass^k consistency & Wilson 95% CI promotion gate
curl -s https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-009-eval-passk-calculator | jq .

# Inspect any live HTTP 402 PAYMENT-REQUIRED v2 header
python3 scripts/probe_x402.py https://axiom-agent-academy.vercel.app/api/x402/academy-api-001-skill-md-linter
```

## 3. Security-Audited Open-Source Skills Marketplace (MIT & Apache-2.0)

We harvested and security-audited **4,054** permissively licensed MIT & Apache-2.0 `SKILL.md` skills from public GitHub ecosystems (removing unsafe pipe-to-shell commands, prompt-override payloads, hidden Unicode/bidi steganography, and vendor lock-in):

- **38 Instant Pay-Per-Skill Modules (`$0.10–$0.25` Base USDC `x402 v2`):** Fetch the complete audited `SKILL.md` + SHA-256 + license attribution directly in JSON via `/api/x402/skill-001-...`
- **14 Curated Domain Skill Mega-Packs (`$7.99–$79` Stripe or USDC):** Frontend, Backend, DevOps/K8s, AppSec, Python/RAG, Finance/Quant, Three.js/GameDev, Product QA, Mobile, Robotics/ROS2, AI Agents/MCP, and the **2,500-Skill Master Audited Vault (`$79`)**.
- **12 Studio-Narrated HD AI Engineering Video Courses (`$29–$299`):** Multi-Agent Control Loops, x402 Protocol Mastery, Agentic Instruction Academy, Deterministic Evals, Hybrid RAG, and Prompt-Injection Defense — voiced with ElevenLabs `eleven_v4` studio instructors with free HD lesson previews on [axiom-agent-academy.vercel.app](https://axiom-agent-academy.vercel.app/).

## License

Starter scripts and documentation in this repository are released under the **MIT License**.
