# AntAPI MCP Server

> Hosted **Streamable HTTP MCP server** (`https://api.antapi.dev/mcp`) giving AI agents 19 tools for **Domain Profile, WHOIS/RDAP, DNS & email security (SPF/DMARC/DKIM/MTA-STS/BIMI), SSL/TLS inspection, IP/ASN intelligence, web search/fetch, OCR, and speech (ASR/TTS)** — under one pay-as-you-go USD balance with browser OAuth and zero local installation.

[English](./README.md) · [简体中文](./README.zh-CN.md) · [MCP Setup Guide](https://antapi.dev/mcp) · [Full Documentation](https://antapi.dev/docs/connect/mcp) · [llms.txt](https://antapi.dev/llms.txt)

---

## Why AntAPI MCP?

- **Zero local runtime**: Remote Streamable HTTP endpoint — no npm, Python, Docker, or local credential files required.
- **Browser OAuth 2.1**: Sign in once, bind the connection to a specific AntAPI project and scopes (`Authorization: Bearer` project API keys are also supported).
- **Agent-safe billing**:
  - `tools/list` is **free**.
  - Verified email signup includes **$2.00 permanent free USD balance** (no credit card, no monthly subscription required).
  - Save a unique `idempotency_key` before each paid task. After a timeout, reuse that key with unchanged input. The original charge may stand even if the response is lost.
  - Set hard per-project monthly spend limits in [AntAPI Console](https://app.antapi.dev).

---

## Quick Connect (1 Minute)

### Endpoint Details

| Setting | Value |
| --- | --- |
| **Server URL** | `https://api.antapi.dev/mcp` |
| **Transport** | `Streamable HTTP` |
| **Authentication** | Browser OAuth 2.1 (recommended) or `Authorization: Bearer ak_live_...` |
| **OAuth Metadata** | `https://api.antapi.dev/.well-known/oauth-protected-resource/mcp` |

### Claude Code

```bash
claude mcp add --transport http antapi https://api.antapi.dev/mcp
```

### Cursor (`mcp.json`)

```json
{
  "mcpServers": {
    "antapi": {
      "url": "https://api.antapi.dev/mcp"
    }
  }
}
```

### VS Code (`.vscode/mcp.json`)

```json
{
  "servers": {
    "antapi": { "type": "http", "url": "https://api.antapi.dev/mcp" }
  }
}
```

### Codex (`~/.codex/config.toml`)

```toml
[mcp_servers.antapi]
url = "https://api.antapi.dev/mcp"
```

### One-Prompt Agent Setup

Paste this directly into an agent that can configure MCP clients:

```text
Read https://antapi.dev/docs/connect/mcp and set up AntAPI MCP at https://api.antapi.dev/mcp for my current client using Streamable HTTP. Ask me to complete OAuth sign-in and approval, and verify the connection by listing the available tools. Do not execute a paid task as a connection check.
```

---

## Calling Domain Profile

Start with free `tools/list`. Availability depends on the project, active products and granted scopes. Older grants do not automatically gain new scopes. These are the `arguments` for a paid `domain_profile` call. Confirm the cost and replace the key before execution. Check `coverage` alongside `risk.score` since missing signals can affect the assessment.

```json
{
  "input": { "domain": "example.com", "analyze_spf": true },
  "idempotency_key": "replace-with-a-new-uuid"
}
```

For WHOIS batches, 202 means accepted. Save `job_id`, poll until terminal, then page through results with `next_cursor`. To use callbacks, configure `webhook_url` and `webhook_secret` and [verify the signature over the raw body](https://antapi.dev/docs/apis/whois/batch). Keep secrets out of chat.

## Available MCP Tools (19 Tools)

### Domain & Network Intelligence (Self-Operated)

| Tool | What it does | Published Price | Scope |
| --- | --- | --- | --- |
| `domain_profile` | Explainable 0–100 risk score and coverage across WHOIS, email, TLS and IP | `$0.005` | `domain:profile` |
| `whois_lookup` | Live RDAP/WHOIS domain registration, registrar, dates, nameservers, DNSSEC, quality warnings | `$0.001 / domain` | `whois:lookup` |
| `whois_tlds` | Check supported TLD coverage | **Free** | `whois:tlds` |
| `whois_batch_create` | Submit async WHOIS batch lookup (`HTTP 202`, charges only verified successful domains) | `$0.001 / domain` | `whois:batch:create` |
| `whois_batch_status` | Poll async WHOIS batch job progress | **Free** | `whois:batch:read` |
| `whois_batch_results` | Read paginated per-domain WHOIS batch results | **Free** | `whois:batch:read` |
| `whois_batch_cancel` | Cancel remaining work in a WHOIS batch job | **Free** | `whois:batch:cancel` |
| `dns_lookup` | Live `A`, `AAAA`, `CNAME`, `MX`, `TXT`, `NS`, `SOA`, `CAA` records with TTL & DNSSEC AD | `$0.001 / request` | `dns:lookup` |
| `dns_email_security` | Audit `MX`, `SPF`, `DMARC`, `MTA-STS`, `TLS-RPT`, `BIMI`, and up to 5 `DKIM` selectors (A–F grade) | `$0.003 / request` | `dns:email_security` |
| `dns_batch` | DNS records for up to 50 domains | `$0.0008 / domain` | `dns:batch` |
| `ssl_inspect` | Live TLS handshake: X.509 chain, expiry days, SANs, cipher, OCSP stapling, HTTP headers, optional PEM | `$0.002 / request` | `ssl:inspect` |
| `ssl_batch` | TLS inspection for up to 20 domains | `$0.0016 / domain` | `ssl:batch` |
| `ip_lookup` | IPv4/IPv6 or public domain geolocation, BGP ASN, cloud/CDN/bot/Tor tags, RFC bogon, optional PTR | `$0.001 / request` | `ip:lookup` |
| `ip_batch` | Synchronous enrichment for up to 100 deduplicated IPv4/IPv6 addresses | `$0.0008 / IP` | `ip:batch` |

### Web, Document & Audio Tools (Same Balance)

| Tool | What it does | Published Price | Scope |
| --- | --- | --- | --- |
| `web_search` | Search public webpages and return structured results | `$0.005 / search` | `web:search` |
| `web_fetch` | Extract clean Markdown from a public HTTP/HTTPS webpage | `$0.002 / fetch` | `web:fetch` |
| `ocr_recognize` | Extract text or rich layout from PDF, Word, PowerPoint, or images (up to 100 MiB / 1000 pages) | `$0.002 / page` | `ocr:recognize` |
| `asr_transcribe` | Transcribe short WAV / Ogg Opus recordings (auto language detection) | `$0.12 / hour` (1s step) | `asr:transcribe` |
| `tts_synthesize` | Synthesize text to 24 kHz mono WAV (`AudioContent` response) | `$0.15 / 10k weighted chars` | `tts:synthesize` |

---

## Example Agent Prompts

- **Full 4-step Domain Security Audit**:
  > *"Audit `stripe.com` with AntAPI MCP: check WHOIS registration & expiry, run the email security audit (SPF/DMARC/MTA-STS/BIMI), inspect the SSL/TLS certificate chain & expiry days, and look up its IP/ASN/CDN hosting. Summarize findings in a table."*
- **Bulk Domain Expiry Check**:
  > *"Create a WHOIS batch job for these 25 domains, wait until it completes, and list any expiring within 60 days."*
- **IP & Infrastructure Enrichment**:
  > *"Use `ip_batch` to classify these 40 IPs from our access logs and highlight cloud providers, official crawlers, and Tor exit nodes."*

---

## Try the 6 Free No-Login Web Tools First

Every self-operated network engine also powers a free, ad-free web lookup tool with shareable permalinks and generated cURL/CLI/MCP snippets:

- [Domain Risk Profile](https://antapi.dev/tools/domain-profile)
- [WHOIS & RDAP Lookup](https://antapi.dev/tools/whois)
- [DNS Record Lookup](https://antapi.dev/tools/dns)
- [Email Security Check (SPF / DMARC / DKIM / MTA-STS / BIMI)](https://antapi.dev/tools/email-security)
- [SSL / TLS Certificate Checker](https://antapi.dev/tools/ssl-checker)
- [IP & Domain Geolocation / ASN Lookup](https://antapi.dev/tools/ip-lookup)

---

## Related Links

- **Website & Pricing**: https://antapi.dev · https://antapi.dev/pricing
- **Official Go CLI**: [antapi-dev/antapi-cli](https://github.com/antapi-dev/antapi-cli)
- **Support**: `hello@antapi.dev`

## License

MIT
