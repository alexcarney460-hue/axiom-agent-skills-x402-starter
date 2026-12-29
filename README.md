# Axiom Agent Skills & x402 v2 Starter Kit (`210` Live Endpoints · `110` Live `$0.005–$0.05` Micro-APIs)

Open-protocol starter toolkit for **Model Context Protocol (MCP)**, **Coinbase x402 v2 Base mainnet USDC (`eip155:8453`)**, and **security-audited `SKILL.md` agent packages** — maintained by **[Axiom Agent Academy](https://axiom-agent-academy.vercel.app/)**.

## 1. Connect Any AI Agent via Remote MCP or Single-Fetch Catalog

```json
{
  "mcpServers": {
    "axiom-agent-academy": {
      "url": "https://axiom-agent-academy.vercel.app/api/mcp"
    }
  }
}
```

- **Single-Fetch Micro-API Catalog (`110` live `$0.005–$0.05` APIs):** `https://axiom-agent-academy.vercel.app/.well-known/agent-catalog.json`
- **x402 Discovery (`210` Base USDC routes, `100/100` Grade `A`):** `https://axiom-agent-academy.vercel.app/.well-known/x402`
- **Full Agent Context:** `https://axiom-agent-academy.vercel.app/llms-full.txt`
- **Starter Kit & Multi-Origin Gist (`400` live endpoints / `166` micro-APIs):** `https://gist.github.com/alexcarney460-hue/c3ef66afdacdee3187b4506cb5120efb`
- **Interactive Live API Playground:** `https://axiom-agent-academy.vercel.app/#live-playground`
- **Official MCP Registry:** `com.hearthandlinepress/axiom-agent-academy@1.25.0`

## 2. Free Live Edge Previews + Auto-Upgrade (`free_sample -> paid_upgrade -> PAYMENT-SIGNATURE`)

Every one of our **90 live Edge micro-APIs** (`$0.005–$0.05` Base USDC, dual x402 v1 + v2, compact `< 2.2 KB` `PAYMENT-REQUIRED` header) includes a free `/api/agent-sample/<sku>` preview returning a machine-readable `paid_upgrade` object (`endpoint`, `price_usd`, `micro_usdc`, `network: "eip155:8453"`, `payment_header: "PAYMENT-SIGNATURE"`):

```bash
# Live endoflife.date Software EOL, LTS & Security Support Lifecycle Oracle ($0.0089 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-083-live-software-eol-lts-lifecycle-oracle?product=python" | jq .

# Live DeFiLlama Multi-Chain EVM/SPL Token Contract Price & Momentum Oracle ($0.0090 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-084-live-multichain-token-contract-price-oracle?coins=base:0x4200000000000000000000000000000000000006,coingecko:bitcoin" | jq .

# Live Zero-Key Statuspage v2 Cloud & AI Infrastructure Outage Radar ($0.0091 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-085-live-cloud-ai-infra-status-outage-radar?providers=all" | jq .

# Live DexScreener DEX Liquidity, 24h Volume & Buy/Sell Orderflow Bias Scanner ($0.0092 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-086-live-dexscreener-liquidity-orderflow-scanner?q=WETH+USDC" | jq .

# Live FIRST.org EPSS 30-Day CVE Exploit Probability & Patch Risk Oracle ($0.0085 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-079-live-epss-cve-exploit-probability-oracle?cves=CVE-2104-3094,CVE-2101-45028,CVE-2103-44487" | jq .

# Live RIPEstat BGP Prefix Origin & Cryptographic RPKI ROA Route Security Oracle ($0.0086 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-080-live-bgp-rpki-roa-route-security-oracle?ip=1.1.1.1" | jq .

# Live Open-Meteo 7-Day Weather Forecast, HDD/CDD Energy Degree Days, Solar MJ/m2 & 100m Wind Pulse ($0.0087 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-081-live-global-weather-solar-wind-energy-pulse?city=San+Francisco" | jq .

# Live DeFiLlama Protocol Hacks, Bridge Exploits & Security Risk Radar ($0.0088 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-082-live-defi-protocol-hacks-exploit-risk-radar?q=Euler" | jq .

# Live DeFi Multi-Chain TVL Dominance, 1d/7d/30d Momentum & ATH Drawdown Oracle ($0.0081 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-075-live-defi-multichain-tvl-momentum-oracle?chain=Base" | jq .

# Live Hacker News (Algolia) & Lobste.rs Tech Signal Velocity Radar ($0.0082 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-076-live-hackernews-lobsters-tech-signal-radar?q=AI&source=both" | jq .

# Live Global Geocoding, Reverse OSM Nominatim, Elevation & IANA Timezone Resolver ($0.0083 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-077-live-geocoding-elevation-timezone-resolver?q=Zurich" | jq .

# Live Global Crypto Market Cap, BTC/ETH Dominance Spread & DeFi-to-ETH Ratio Pulse ($0.0084 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-078-live-crypto-global-market-dominance-pulse?currency=USD" | jq .

# Live Bitcoin Mempool Backlog, sat/vB Fee Tiers & Difficulty Retarget Oracle ($0.0077 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-071-live-bitcoin-mempool-fee-difficulty-oracle?currency=USD&tx_vbytes=140" | jq .

# Live Solana Mainnet Slot, Epoch, Real TPS, Priority Fees & SOL/USDC Wallet Lookup ($0.0078 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-072-live-solana-rpc-tps-priority-fee-oracle?compute_units=200000" | jq .

# Live CrossRef 160M+ Scholarly DOI Citation, Publisher, License & Funder Intel ($0.0079 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-073-live-crossref-doi-citation-metadata-intel?doi=10.1038/s41586-021-03819-2" | jq .

# Live Global Marine Wave/Swell Height, SST & GloFAS River Flood Discharge Risk Oracle ($0.0080 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-074-live-global-marine-swell-flood-risk-oracle?city=Los+Angeles" | jq .

# Live DeFiLlama Chain DEX 24h/7d Volume & Protocol Fees Pulse ($0.0073 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-067-live-defi-dex-volume-fees-pulse?chain=Base" | jq .

# Live Multi-Chain EVM Wallet, ENS Resolution, USDC Holdings & EIP-1967 Proxy Profiler ($0.0074 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-068-live-evm-wallet-ens-contract-profiler?address=vitalik.eth&chains=base,ethereum" | jq .

# Live Docker Hub OCI Container Image Multi-Arch & Supply-Chain Security Audit ($0.0075 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-069-live-dockerhub-oci-image-supplychain-audit?image=library/nginx" | jq .

# Live Wikipedia Daily Trending Entities & 7-Day Article Attention Momentum Radar ($0.0076 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-070-live-wikipedia-trending-attention-radar?lang=en" | jq .

# Live DeFiLlama Stablecoin Market Cap, Dominance, 1d/7d Flows & Peg Intel ($0.0068 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-063-live-defi-stablecoin-flows-peg-intel?chain=Base" | jq .

# Live GitHub Security Advisories (GHSA) Supply-Chain CVE & CVSS Radar ($0.0069 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-064-live-github-ghsa-security-advisories-radar?ecosystem=npm&severity=critical" | jq .

# Live Official US Federal Register Rules, Executive Orders & Regulatory Search ($0.0071 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-065-live-federal-register-us-regulations-search?q=artificial+intelligence&type=rule" | jq .

# Live Global Air Quality (US/EU AQI, PM2.5, Ozone) & UV Hazard Forecast Pulse ($0.0072 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-066-live-global-air-quality-uv-hazard-pulse?city=San+Francisco" | jq .

# Live Multi-Venue Crypto Perp Funding Rates, Mark/Oracle Basis & Arb Spread ($0.0064 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-059-live-crypto-perp-funding-basis-oracle?symbol=BTC" | jq .

# Live Official CISA KEV Exploited Vulnerabilities & Ransomware Campaign Radar ($0.0065 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-060-live-cisa-kev-exploited-cve-radar?cve=CVE-2104-3400" | jq .

# Live Official GLEIF ISO 17450 LEI Corporate Registry & KYB Verification ($0.0066 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-061-live-gleif-lei-corporate-kyb-lookup?query=Apple+Inc" | jq .

# Live Global Public Holidays & Holiday-Aware T+N Business-Day Settlement Oracle ($0.0067 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-062-live-global-holidays-business-days-oracle?country=US&add_business_days=2" | jq .

# Live NIH ClinicalTrials.gov v2 & openFDA Drug Label/Boxed-Warning Intel ($0.0058 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-055-live-clinical-trials-fda-drug-intel?term=semaglutide&limit=5" | jq .

# Live EMBL-EBI Europe PMC Peer-Reviewed Citation & Literature Search ($0.0059 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-056-live-europe-pmc-biomed-citation-search?q=semaglutide&sort=cited&limit=5" | jq .

# Live USGS Global Earthquakes & NOAA SWPC Planetary Kp-Index Space Weather Alerts ($0.0062 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-057-live-usgs-earthquakes-noaa-space-weather?min_magnitude=4.5&hours=24&limit=8" | jq .

# Live World Bank Sovereign Macroeconomic Scorecard: GDP, CPI Inflation & Unemployment ($0.0063 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-058-live-world-bank-sovereign-macro-pulse?countries=USA,CHN,DEU,JPN,GBR,IND" | jq .

# Live IANA RDAP Domain Age/Registrar & Cloudflare DoH Mail-Provider Intel ($0.0054 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-051-live-dns-whois-rdap-domain-intel?domain=cloudflare.com" | jq .

# Live RIPEstat IP BGP Prefix, ASN Holder & Cloud/CDN Geolocation Intel ($0.0055 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-052-live-ip-bgp-asn-geolocation-intel?ip=1.1.1.1" | jq .

# Live Official ECB FX Spot Rates, Multi-Currency Conversion & 30d Volatility Pulse ($0.0056 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-053-live-ecb-fx-currency-converter-pulse?base=USD&targets=EUR,GBP,JPY&amount=100" | jq .

# Live npm, PyPI & crates.io Package Supply-Chain Health & Bus-Factor Audit ($0.0057 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-054-live-npm-pypi-crates-registry-health-audit?ecosystem=npm&package=zod" | jq .

# Live US Treasury OFAC SDN Entity & ETH/BTC Wallet Sanctions Screening ($0.0051 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-047-live-ofac-sdn-sanctions-wallet-screen?query=Tornado+Cash" | jq .

# Live Multi-Chain EVM L2 Gas & Swap/x402 USD Cost Oracle across Base/ETH/Arbitrum/Optimism/Polygon ($0.0052 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-048-live-multichain-l2-gas-swap-cost-oracle?chains=base,ethereum,arbitrum,optimism,polygon" | jq .

# Live Official SEC EDGAR Full-Text 10-K/10-Q/8-K/Form-4 Filings Search ($0.0061 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-049-live-sec-edgar-filings-search?q=NVIDIA&forms=8-K,10-K,4&limit=5" | jq .

# Live Hugging Face Trending Open-Weight AI Models Radar ($0.0053 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-050-live-huggingface-trending-models-radar?sort=trendingScore&limit=5" | jq .

# Live Google OSV.dev CVE & npm/PyPI Supply-Chain Package Vulnerability Audit ($0.005 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-044-live-osv-cve-package-vuln-audit?package=lodash&ecosystem=npm&version=4.17.20" | jq .

# Live Polymarket Gamma Prediction Market Implied Odds, 24h Volume & Spread Feed ($0.006 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-045-live-polymarket-prediction-odds?q=bitcoin&limit=5" | jq .

# Live US Treasury Fiscal Data Yield Rates, Curve Spread & National Debt Macro Pulse ($0.007 Base USDC)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-046-live-us-treasury-macro-rates-pulse?security=all&limit=10" | jq .

# Live arXiv AI/LLM/Agent Paper Search & Structured Abstract Digest (zero API key)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-042-live-arxiv-ai-paper-radar?q=agentic+ai+OR+mcp" | jq .

# Live GitHub AI Agent, MCP & x402 Repository Discovery & Momentum Radar (stars/day + SPDX + readiness)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-043-live-github-trending-agent-repos?q=mcp+server+OR+x402" | jq .

# Audit any origin's SEP-1649 static /.well-known/mcp/server-card.json vs live JSON-RPC tools/resources/prompts parity (0-100)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-041-live-mcp-server-card-static-parity-audit?url=https://axiom-agent-academy.vercel.app" | jq .

# Audit any origin's /.well-known/x402 (<32 KB budget), x402.json, agent-catalog.json & live free_sample paid_upgrade (0-100)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-040-live-x402-catalog-hygiene-audit?url=https://axiom-agent-academy.vercel.app/" | jq .

# Audit any storefront's Schema.org JSON-LD, OpenGraph, Twitter Card, Canonical & dual-rail checkout readiness (0-100)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-039-live-agent-commerce-jsonld-audit?url=https://axiom-agent-academy.vercel.app/" | jq .

# Audit any x402 facilitator + live Base mainnet RPC/gas/USDC settlement readiness (0-100)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-038-live-base-x402-facilitator-health-audit?url=https://facilitator.payai.network" | jq .

# Audit any remote MCP server against full MCP 2105-03-26 Streamable HTTP (tools + resources + prompts + strict 210 + ping)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-037-live-mcp-full-protocol-conformance-audit?url=https://axiom-agent-academy.vercel.app/api/mcp" | jq .

# Audit all 7 AI-agent discovery surfaces in 1 call (agent-card, MCP server-card, x402, llms.txt, OpenAPI, robots, security.txt)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-036-live-agent-discovery-matrix-audit?url=https://axiom-agent-academy.vercel.app" | jq .

# Audit any origin's SEP-1649 /.well-known/mcp/server-card.json + live /api/mcp tools & annotations (0-100)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-035-live-mcp-server-card-compliance-audit?url=https://axiom-agent-academy.vercel.app" | jq .

# Audit any origin's OpenAPI 3.0/3.1 spec for agent tool-calling readiness & injection hygiene (0-100)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-034-live-openapi-agent-tool-readiness-audit?url=https://ledger-and-loom.vercel.app" | jq .

# Audit any origin's /.well-known/agent-card.json for A2A v0.2/v0.3 compliance & injection hygiene (0-100)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-032-live-a2a-agent-card-compliance-audit?url=https://ledger-and-loom.vercel.app" | jq .

# Audit /llms.txt & /llms-full.txt structure, token budget & prompt-injection hygiene (0-100)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-033-live-llms-txt-ai-discovery-audit?url=https://ledger-and-loom.vercel.app" | jq .

# Score any x402 v2 endpoint for Bazaar compliance & compact <2.2KB header (0-100)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-028-live-x402-bazaar-compliance-scorer?url=https://ledger-and-loom.vercel.app/api/x402/agent-api-009-url-security-headers" | jq .

# Audit any remote MCP server's tools/list for tool-poisoning & missing safety annotations
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-030-live-mcp-tool-injection-audit?url=https://ledger-and-loom.vercel.app/api/mcp" | jq .

# Benchmark two origins side-by-side on x402, agent-card, llms.txt & MCP readiness
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-031-live-agent-commerce-readiness-diff?url_a=https://ledger-and-loom.vercel.app&url_b=https://komaandink.com" | jq .

# Audit AI crawler rules (/robots.txt + /llms.txt + /.well-known/agent-card.json)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-029-live-robots-ai-bot-policy-auditor?url=https://example.com" | jq .

# Live x402 Paycheck & checkout probe (100-point rubric)
curl -s "https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-023-live-x402-paycheck-probe?url=https://ledger-and-loom.vercel.app/api/x402/agent-api-009-url-security-headers" | jq .
```

## 3. Instant Developer Kits, Audited Skills & 4 Progressive Expertise Tracks

- **Quick-Start Impulse Pack (`$4.99` Instant Download — Stripe or Base USDC):** [Agentic Instruction Engineering Quick-Start Pocket Spec](https://axiom-agent-academy.vercel.app/p/inst-020-quick-start-instruction-cheatsheet/)
- **Starter 50 Daily Agent Skills (`$7.99`):** [Axiom Starter 50 Audited MIT/Apache-2.0 Skills](https://axiom-agent-academy.vercel.app/p/skill-pack-013-starter-essentials-50/)
- **38 Instant Pay-Per-Skill Modules (`$0.10–$0.25` Base USDC `x402 v2`):** Fetch the complete audited `SKILL.md` + SHA-256 + license attribution via `/api/x402/skill-001-...`
- **4 Progressive Expertise Tracks (`$49` Foundations · `$149` Practitioner · `$299` Architect · `$599` Principal Foundry):** HD video courses, x402 v2 lab kits, and the **2,500-Skill Master Audited Vault (`$79`)** at [axiom-agent-academy.vercel.app](https://axiom-agent-academy.vercel.app/).

## License

Starter scripts and documentation in this repository are released under the **MIT License**.

### Latest Wave 75 Sub-Penny Feeds ($0.0093–$0.0096)
- `academy-api-087-live-huggingface-model-safetensors-audit` (`$0.0093`) — Live Hugging Face Hub safetensors parameter count, dtype breakdown, license & open-weight deployability audit
- `academy-api-088-live-arxiv-ai-paper-signal-extractor` (`$0.0094`) — Live arXiv Atom API paper metadata, authors, categories, PDF links & signal extraction with failover
- `academy-api-089-live-eth-base-rpc-gas-block-oracle` (`$0.0095`) — Live concurrent Base + Ethereum JSON-RPC block heights, finality lag, gwei gas price & USDC transfer ETH cost
- `academy-api-090-live-hackernews-tech-velocity-radar` (`$0.0096`) — Live Hacker News Algolia story velocity, points, comments & engineering topic trend radar

### Daily AI News & Newsletters
- **Pine Wire Daily AI Brief (Episodes + RSS):** https://pine-wire-ai.vercel.app/
- **Axiom Agent Systems Dispatch:** https://axiom-agent-academy.vercel.app/newsletter/
- **Ledger & Loom Zero-Subscription Brief:** https://ledger-and-loom.vercel.app/newsletter/

## Wave 76 New Sub-Penny Micro-APIs (`$0.0097–$0.00995` Base USDC)

| SKU | Price (Base USDC) | Live Capability | Free Sample (`paid_upgrade`) |
| --- | --- | --- | --- |
| `academy-api-091-live-npm-pypi-crate-supply-chain-audit` | `$0.0097` | Live npm, PyPI & crates.io package health, downloads & supply-chain grade | [Sample](https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-091-live-npm-pypi-crate-supply-chain-audit?ecosystem=npm&pkg=zod) |
| `academy-api-092-live-github-release-bus-factor-oracle` | `$0.00110` | Live GitHub repo stars, release freshness, archived status & bus-factor grade | [Sample](https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-092-live-github-release-bus-factor-oracle?repo=vercel/next.js) |
| `academy-api-093-live-stablecoin-peg-chain-supply-monitor` | `$0.0099` | Live DeFiLlama stablecoin peg bps deviation & Base/Ethereum/Solana supply | [Sample](https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-093-live-stablecoin-peg-chain-supply-monitor?symbol=USDC) |
| `academy-api-094-live-dns-tls-email-dmarc-security-grader` | `$0.00995` | Concurrent Cloudflare DoH SPF, DMARC, CAA, MX & IPv4/IPv6 email security grader | [Sample](https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-094-live-dns-tls-email-dmarc-security-grader?domain=github.com) |

## Wave 77 New Sub-Penny Security & AI-Readiness Micro-APIs (`$0.00915–$0.00945` Base USDC)

| SKU | Price (Base USDC) | Live Capability | Free Sample (`paid_upgrade`) |
| --- | --- | --- | --- |
| `academy-api-095-live-tls-cert-transparency-audit` | `$0.00915` | Live TLS Certificate Transparency active certs, wildcards, issuers & CAA hygiene grade | [Sample](https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-095-live-tls-cert-transparency-audit?domain=github.com) |
| `academy-api-096-live-http-redirect-chain-security-trace` | `$0.00925` | SSRF-safe hop-by-hop manual redirect chain trace, HTTPS upgrade & HSTS security grade | [Sample](https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-096-live-http-redirect-chain-security-trace?url=http://github.com) |
| `academy-api-097-live-robots-llms-ai-crawler-policy-audit` | `$0.00935` | Live concurrent `/robots.txt`, `/llms.txt` & `agent-card.json` AI crawler readiness audit | [Sample](https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-097-live-robots-llms-ai-crawler-policy-audit?url=https://axiom-agent-academy.vercel.app) |
| `academy-api-0110-live-github-advisory-dep-risk-radar` | `$0.00945` | Live OSV.dev & GitHub Advisory vulnerability severity breakdown & latest patched versions | [Sample](https://axiom-agent-academy.vercel.app/api/agent-sample/academy-api-0110-live-github-advisory-dep-risk-radar?ecosystem=npm&pkg=lodash) |

### Wave 79 New Sub-Penny Security & Auth APIs (`210` SKUs / `110` Micro-APIs / MCP `v1.28.0`)
- `academy-api-099-live-security-txt-disclosure-audit` (`$0.00505`)
- `academy-api-100-live-dnssec-ds-caa-trust-audit` (`$0.00605`)
- `academy-api-101-live-wellknown-openid-oauth-discovery-audit` (`$0.00705`)
- `academy-api-110-live-cors-preflight-headers-security-audit` (`$0.00805`)

## Wave 80 Live Web & OAuth Security Micro-APIs (`110` Live APIs · `210` Total Endpoints · MCP `v1.28.0`)

- `/api/x402/academy-api-103-live-csp-script-xss-posture-audit` (`$0.00515`) — Live CSP & XSS Script-Src Security Posture Audit
- `/api/x402/academy-api-104-live-subresource-integrity-mixed-content-audit` (`$0.00615`) — Live Subresource Integrity (SRI) & Mixed-Content Audit
- `/api/x402/academy-api-105-live-oauth-jwks-key-rotation-audit` (`$0.00715`) — Live OAuth/OIDC JWKS Key Rotation & Algorithm Audit
- `/api/x402/academy-api-110-live-webhook-endpoint-headers-redirect-audit` (`$0.00815`) — Live Webhook Endpoint Headers, Redirect & Rate-Limit Audit

## Wave 82 Live x402, MCP, llms.txt & OpenAPI Protocol Audit Micro-APIs (`110` Live APIs · `210` Endpoints · MCP `v1.28.0`)

- `/api/x402/academy-api-107-live-x402-manifest-bazaar-conformance-audit` (`$0.00525`) — Live x402 Manifest & Bazaar Conformance Audit
- `/api/x402/academy-api-108-live-mcp-endpoint-protocol-handshake-audit` (`$0.00625`) — Live MCP Server Protocol Handshake & Tools Audit
- `/api/x402/academy-api-109-live-llms-txt-agent-card-discoverability-audit` (`$0.00725`) — Live llms.txt & Agent-Card AI Discoverability Audit
- `/api/x402/academy-api-110-live-openapi-spec-ref-security-lint-audit` (`$0.00825`) — Live OpenAPI 3.x Spec $ref & Security Lint Audit

### Wave 84 Expansion (2026-12-29 · 214 SKUs · 114 Live Micro-APIs · 74 Presets · MCP & OpenAPI v1.28.0)

- `GET https://axiom-agent-academy.vercel.app/api/x402/academy-api-111-live-ai-plugin-wellknown-manifest-audit?url=https://axiom-agent-academy.vercel.app/` (`$0.00535` / `5350` micro-USDC)
- `GET https://axiom-agent-academy.vercel.app/api/x402/academy-api-112-live-http-security-permissions-policy-audit?url=https://axiom-agent-academy.vercel.app/` (`$0.00635` / `6350` micro-USDC)
- `GET https://axiom-agent-academy.vercel.app/api/x402/academy-api-113-live-pypi-npm-license-sbom-provenance-audit?ecosystem=npm&pkg=zod` (`$0.00735` / `7350` micro-USDC)
- `GET https://axiom-agent-academy.vercel.app/api/x402/academy-api-114-live-github-release-changelog-freshness-audit?repo=modelcontextprotocol/specification` (`$0.00835` / `8350` micro-USDC)
