# AntAPI MCP 服务

> 托管式 **Streamable HTTP MCP 服务**（`https://api.antapi.dev/mcp`），通过浏览器 OAuth 一次为 AI Agent 接入 19 个生产级工具：覆盖 **域名风险画像、WHOIS/RDAP、DNS 与邮件安全体检（SPF/DMARC/DKIM/MTA-STS/BIMI）、SSL/TLS 证书检测、IP/ASN 情报、网页搜索抓取、OCR 与语音（ASR/TTS）**——零本地部署、统一按量美元余额。

[English](./README.md) · [简体中文](./README.zh-CN.md) · [MCP 接入页](https://antapi.dev/zh-CN/mcp) · [完整接入文档](https://antapi.dev/zh-CN/docs/connect/mcp)

---

## 核心特性

- **零本地进程**：远程 Streamable HTTP 端点，无需在本地安装 Node/Python/Docker 或手动维护多套第三方密钥。
- **浏览器 OAuth 2.1 授权**：按项目与细粒度 Scope 授权（同时支持项目 API Key `Authorization: Bearer ak_live_...`）。
- **面向 Agent 的计费与风控护栏**：
  - 发现工具（`tools/list`）**免费**；
  - 验证邮箱注册即赠 **$2.00 永久有效美元体验余额**（无需信用卡、无需月度订阅）；
  - 每个付费任务先保存唯一的 `idempotency_key`。超时后重试时沿用原键与原参数，响应丢失时仍可能已计费。
  - 可在 [AntAPI Console](https://app.antapi.dev) 为每个项目设置月度硬预算上限。

---

## 1 分钟快速接入

- **服务地址**：`https://api.antapi.dev/mcp`
- **传输方式**：`Streamable HTTP`
- **认证方式**：浏览器 OAuth（推荐）或项目 API Key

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

### 一句话交给 Agent 自动配置

```text
阅读 https://antapi.dev/zh-CN/docs/connect/mcp，为我当前使用的客户端配置 AntAPI MCP，地址为 https://api.antapi.dev/mcp，使用 Streamable HTTP。请我完成 OAuth 登录和授权，最后列出可用工具以验证连接。不要执行付费任务来检查连接。
```

---

## 调用域名风险画像

先用免费的 `tools/list` 检查可见工具。旧授权不会自动增加权限，缺少工具时请检查项目、产品可用性与授权范围。下方为付费 `domain_profile` 的 `arguments` 示例，执行前请确认费用、替换幂等键。结合 `coverage` 解读 `risk.score`，缺失信号不代表安全。

```json
{
  "input": { "domain": "example.com", "analyze_spf": true },
  "idempotency_key": "replace-with-a-new-uuid"
}
```

WHOIS 批量提交返回 202 表示已受理。保存 `job_id`，轮询至终态，按 `next_cursor` 逐页读取。使用回调时可配置 `webhook_url` 与 `webhook_secret`，[按原始请求体验签](https://antapi.dev/zh-CN/docs/apis/whois/batch)。避免在聊天中粘贴密钥。

## 19 个已开放工具与公开单价

| 工具 | 能力说明 | 公开单价 | Scope |
| --- | --- | --- | --- |
| `domain_profile` | 整合 WHOIS、邮件、TLS 与 IP 信号，返回 0–100 风险评分与覆盖情况 | `$0.005` | `domain:profile` |
| `whois_lookup` | 实时 RDAP/WHOIS 注册状态、注册商、到期时间、NS 与质量提示 | `$0.001 / 域名` | `whois:lookup` |
| `whois_tlds` | 查询支持的 TLD 覆盖范围 | **免费** | `whois:tlds` |
| `whois_batch_create` | 创建异步 WHOIS 批量任务（终态仅按成功域名计费） | `$0.001 / 域名` | `whois:batch:create` |
| `whois_batch_status` | 查询进度 | 免费 | `whois:batch:read` |
| `whois_batch_results` | 分页读取结果 | 免费 | `whois:batch:read` |
| `whois_batch_cancel` | 取消剩余任务 | 免费 | `whois:batch:cancel` |
| `dns_lookup` | 实时解析 A/AAAA/CNAME/MX/TXT/NS/SOA/CAA 与 DNSSEC AD | `$0.001 / 次` | `dns:lookup` |
| `dns_email_security` | 一键体检 MX/SPF/DMARC/MTA-STS/TLS-RPT/BIMI/DKIM（A–F 评级） | `$0.003 / 次` | `dns:email_security` |
| `dns_batch` | 同步查询最多 50 个域名 | `$0.0008 / 域名` | `dns:batch` |
| `ssl_inspect` | 实时 TLS 握手检测证书链、过期天数、SAN、加密套件、OCSP 与 HTTP 头 | `$0.002 / 次` | `ssl:inspect` |
| `ssl_batch` | 同步检测最多 20 个域名 | `$0.0016 / 域名` | `ssl:batch` |
| `ip_lookup` | IPv4/IPv6 或公网域名归属地、BGP ASN、云/CDN/爬虫/Tor 标签与 PTR | `$0.001 / 次` | `ip:lookup` |
| `ip_batch` | 单次同步批量查询最多 100 个去重 IP | `$0.0008 / IP` | `ip:batch` |
| `web_search` | 网页搜索 | $0.005 / 次 | `web:search` |
| `web_fetch` | 提取 Markdown 正文 | $0.002 / 次 | `web:fetch` |
| `ocr_recognize` | PDF / Word / PPT / 图片文字与富版面提取（最高 100 MiB） | `$0.002 / 页` | `ocr:recognize` |
| `asr_transcribe` | 短录音转文字 | $0.12 / 小时 | `asr:transcribe` |
| `tts_synthesize` | 合成 WAV 语音 | $0.15 / 万加权字符 | `tts:synthesize` |

---

## 先免登录体验 6 个免费在线工具

- [域名风险画像](https://antapi.dev/zh-CN/tools/domain-profile)
- [WHOIS 域名查询](https://antapi.dev/zh-CN/tools/whois)
- [DNS 记录查询](https://antapi.dev/zh-CN/tools/dns)
- [域名邮件安全检测](https://antapi.dev/zh-CN/tools/email-security)
- [SSL 证书检测](https://antapi.dev/zh-CN/tools/ssl-checker)
- [IP 与域名归属地 / ASN 查询](https://antapi.dev/zh-CN/tools/ip-lookup)

## 开源许可

MIT
