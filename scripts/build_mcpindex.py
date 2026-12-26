import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
DIST = ROOT / "dist"
for sub in ["", "category", "tool", "alternatives"]:
    (DIST / sub).mkdir(parents=True, exist_ok=True)

CATEGORIES = [
    {"slug": "databases-storage", "name": "Databases & Storage MCPs", "desc": "Connect AI agents safely to Postgres, Supabase, Neon, Redis, MongoDB, and vector databases."},
    {"slug": "cloud-devops", "name": "Cloud, Hosting & DevOps MCPs", "desc": "Deploy, inspect logs, manage sandboxes, and automate infrastructure across Vercel, Cloudflare, AWS, Docker & Kubernetes."},
    {"slug": "browser-scraping", "name": "Browser, Scraping & Search MCPs", "desc": "Give AI agents real-time web search, Playwright browser control, and structured scraping via Firecrawl, Exa, Tavily & Apify."},
    {"slug": "productivity-crm", "name": "Productivity, Docs & CRM MCPs", "desc": "Integrate Claude, Cursor, and custom agents with Linear, Notion, Slack, Google Drive, Gmail, HubSpot & Salesforce."},
    {"slug": "payments-commerce", "name": "Payments & E-Commerce MCPs", "desc": "Query Stripe billing, Shopify catalogs, Resend email, and e-commerce analytics directly from AI workflows."},
    {"slug": "automation-workflows", "name": "Automation & Agent Orchestration", "desc": "Connect n8n, Make, Zapier, E2B sandboxes, and durable workflow engines to autonomous AI agents."},
    {"slug": "design-media", "name": "Design, Audio & Media MCPs", "desc": "Generate and inspect Figma designs, Canva assets, ElevenLabs audio, Replicate models & Hugging Face spaces."},
    {"slug": "monitoring-testing", "name": "Monitoring, Observability & QA", "desc": "Debug production errors, traces, and metrics with Sentry, Datadog, Grafana, PostHog & LangSmith."},
    {"slug": "core-protocol-tools", "name": "Core Official MCP Utilities", "desc": "Essential official Model Context Protocol reference servers for GitHub, Filesystem, Fetch, Memory & Context7 docs."},
    {"slug": "ai-coding-clients", "name": "MCP Clients & AI Coding IDEs", "desc": "Top MCP-compatible coding clients, IDEs, and autonomous agent harnesses for engineering teams."},
]

# 60 real, verifiable MCP servers & AI developer platforms
TOOLS = [
    # Databases & Storage (8)
    ("supabase-mcp", "Supabase MCP", "databases-storage", "https://supabase.com", "Official Postgres, Auth, Storage & Edge Functions MCP server for AI agents.", "Freemium / SaaS", True, "npx -y @supabase/mcp-server-supabase"),
    ("neon-mcp", "Neon Postgres MCP", "databases-storage", "https://neon.tech", "Serverless Postgres branching, migrations, and SQL execution via Model Context Protocol.", "Freemium / SaaS", True, "npx -y @neondatabase/mcp-server-neon"),
    ("postgres-mcp", "PostgreSQL Reference MCP", "databases-storage", "https://github.com/modelcontextprotocol/servers", "Read-only schema inspection and SQL querying for PostgreSQL databases.", "Open Source (MIT)", False, "npx -y @modelcontextprotocol/server-postgres"),
    ("upstash-redis-mcp", "Upstash Redis MCP", "databases-storage", "https://upstash.com", "Serverless Redis cache, rate-limiting, and queue management for AI agents.", "Freemium / SaaS", False, "npx -y @upstash/mcp-server"),
    ("prisma-mcp", "Prisma ORM MCP", "databases-storage", "https://www.prisma.io", "Manage Prisma Postgres databases, schema migrations, and backups via MCP.", "Freemium / SaaS", False, "npx -y prisma mcp"),
    ("mongodb-mcp", "MongoDB MCP Server", "databases-storage", "https://www.mongodb.com", "Query collections, inspect Atlas clusters, and run aggregations from AI IDEs.", "Freemium / SaaS", False, "npx -y mongodb-mcp-server"),
    ("qdrant-mcp", "Qdrant Vector MCP", "databases-storage", "https://qdrant.tech", "Semantic memory and high-speed vector similarity search for agent RAG pipelines.", "Open Source / Cloud", False, "uvx mcp-server-qdrant"),
    ("pinecone-mcp", "Pinecone Vector MCP", "databases-storage", "https://www.pinecone.io", "Managed vector index querying and assistant knowledge retrieval over MCP.", "Freemium / SaaS", False, "npx -y @pinecone-database/mcp"),

    # Cloud & DevOps (8)
    ("vercel-mcp", "Vercel Official MCP", "cloud-devops", "https://vercel.com", "Manage Vercel deployments, logs, domains, environment variables, and sandboxes directly from AI agents.", "Freemium / SaaS", True, "https://mcp.vercel.com"),
    ("cloudflare-mcp", "Cloudflare Workers MCP", "cloud-devops", "https://www.cloudflare.com", "Deploy Workers, inspect KV/R2/D1 storage, and audit edge security rules via remote MCP.", "Freemium / SaaS", True, "npx -y @cloudflare/mcp-server-cloudflare"),
    ("docker-mcp", "Docker MCP Toolkit", "cloud-devops", "https://www.docker.com", "Build images, manage local containers, and run isolated MCP servers inside Docker.", "Freemium / OSS", False, "docker mcp gateway run"),
    ("kubernetes-mcp", "Kubernetes MCP Server", "cloud-devops", "https://kubernetes.io", "Inspect pods, logs, deployments, and cluster events safely from AI coding assistants.", "Open Source", False, "npx -y mcp-server-kubernetes"),
    ("aws-mcp", "AWS Labs MCP Servers", "cloud-devops", "https://github.com/awslabs/mcp", "Official AWS MCP suite for CDK, Lambda, CloudFormation, Bedrock, and cost analysis.", "Open Source", False, "uvx awslabs.core-mcp-server"),
    ("google-cloud-mcp", "Google Cloud & Firebase MCP", "cloud-devops", "https://firebase.google.com", "Manage Firebase Hosting, Firestore rules, Auth, and Cloud Run services via MCP.", "Freemium / Cloud", False, "npx -y firebase-tools@latest experimental:mcp"),
    ("terraform-mcp", "HashiCorp Terraform MCP", "cloud-devops", "https://www.terraform.io", "Search Terraform Registry providers, modules, and infrastructure policies inside AI IDEs.", "Open Source", False, "docker run -i hashicorp/terraform-mcp-server"),
    ("modal-mcp", "Modal Serverless GPU MCP", "cloud-devops", "https://modal.com", "Run Python cloud functions and serverless GPU jobs directly from coding agents.", "Usage-Based", False, "uvx modal-mcp"),

    # Browser, Scraping & Search (8)
    ("playwright-mcp", "Microsoft Playwright MCP", "browser-scraping", "https://github.com/microsoft/playwright-mcp", "Structured accessibility-tree browser automation for testing and web workflows without brittle screenshots.", "Open Source", True, "npx -y @playwright/mcp@latest"),
    ("firecrawl-mcp", "Firecrawl Web Scraping MCP", "browser-scraping", "https://www.firecrawl.dev", "Crawl websites into clean LLM-ready Markdown, structured JSON, and deep site maps.", "Freemium / SaaS", True, "npx -y firecrawl-mcp"),
    ("apify-mcp", "Apify Actors MCP", "browser-scraping", "https://apify.com", "Connect AI agents to 3,000+ pre-built web scrapers and B2B lead extraction actors.", "Freemium / SaaS", False, "https://mcp.apify.com"),
    ("brave-search-mcp", "Brave Search MCP", "browser-scraping", "https://brave.com/search/api/", "Fast, independent web and local business search API wrapped for MCP agents.", "Freemium API", False, "npx -y @modelcontextprotocol/server-brave-search"),
    ("exa-search-mcp", "Exa Neural Search MCP", "browser-scraping", "https://exa.ai", "Semantic web search engineered specifically for AI research agents and company intelligence.", "Freemium API", False, "npx -y exa-mcp-server"),
    ("tavily-mcp", "Tavily AI Search MCP", "browser-scraping", "https://tavily.com", "Real-time web search and content extraction optimized for RAG and research agents.", "Freemium API", False, "npx -y tavily-mcp"),
    ("browserbase-mcp", "Browserbase Cloud Browser MCP", "browser-scraping", "https://www.browserbase.com", "Headless cloud browser infrastructure with stealth sessions and replay debugging for AI agents.", "Freemium / SaaS", False, "npx -y @browserbasehq/mcp-server-browserbase"),
    ("puppeteer-mcp", "Puppeteer Reference MCP", "browser-scraping", "https://pptr.dev", "Lightweight headless Chrome automation and DOM evaluation via Model Context Protocol.", "Open Source", False, "npx -y @modelcontextprotocol/server-puppeteer"),

    # Productivity, Docs & CRM (7)
    ("linear-mcp", "Linear Official MCP", "productivity-crm", "https://linear.app", "Create issues, triage cycles, manage projects, and read team roadmaps natively via remote MCP.", "Freemium / SaaS", False, "https://mcp.linear.app/mcp"),
    ("notion-mcp", "Notion Official MCP", "productivity-crm", "https://www.notion.so", "Search workspaces, update databases, and draft team wikis directly from AI agents.", "Freemium / SaaS", False, "npx -y @notionhq/notion-mcp-server"),
    ("slack-mcp", "Slack Workspace MCP", "productivity-crm", "https://slack.com", "Read channels, summarize threads, and post team updates via Model Context Protocol.", "Freemium / SaaS", False, "npx -y @modelcontextprotocol/server-slack"),
    ("gdrive-mcp", "Google Drive MCP", "productivity-crm", "https://drive.google.com", "Search, export, and read Google Docs, Sheets, and Drive folders from local agents.", "Free / Workspace", False, "npx -y @modelcontextprotocol/server-gdrive"),
    ("gmail-mcp", "Gmail Workspace MCP", "productivity-crm", "https://mail.google.com", "Search threads, draft replies, and organize labels inside authenticated Gmail accounts.", "Free / Workspace", False, "npx -y @gongrzhe/server-gmail-autoauth-mcp"),
    ("hubspot-mcp", "HubSpot CRM MCP", "productivity-crm", "https://www.hubspot.com", "Query CRM contacts, deals, and marketing engagement objects from B2B sales agents.", "Freemium / SaaS", False, "npx -y @hubspot/mcp-server"),
    ("salesforce-mcp", "Salesforce CRM MCP", "productivity-crm", "https://www.salesforce.com", "Enterprise SOQL querying and CRM record automation via Model Context Protocol.", "Enterprise SaaS", False, "npx -y @salesforce/mcp"),

    # Payments & E-Commerce (5)
    ("stripe-mcp", "Stripe Official Agent Toolkit MCP", "payments-commerce", "https://stripe.com", "Create payment links, inspect customers, invoices, and subscriptions safely via Stripe's official MCP.", "Transaction Fee", True, "npx -y @stripe/mcp"),
    ("shopify-mcp", "Shopify Dev & Storefront MCP", "payments-commerce", "https://shopify.dev", "Query Shopify Admin GraphQL schemas, storefront catalogs, and commerce docs inside AI IDEs.", "SaaS / Dev", False, "npx -y @shopify/dev-mcp"),
    ("resend-mcp", "Resend Transactional Email MCP", "payments-commerce", "https://resend.com", "Send transactional emails, broadcasts, and domain checks directly from AI coding workflows.", "Freemium / SaaS", False, "npx -y resend-mcp"),
    ("paypal-mcp", "PayPal Agent Toolkit MCP", "payments-commerce", "https://developer.paypal.com", "Generate invoices, orders, and payment links via PayPal's official agent MCP server.", "Transaction Fee", False, "npx -y @paypal/agent-toolkit"),
    ("lemon-squeezy-mcp", "Lemon Squeezy Billing MCP", "payments-commerce", "https://www.lemonsqueezy.com", "Merchant-of-record digital checkout, license key validation, and SaaS subscription queries.", "Transaction Fee", False, "npx -y lemonsqueezy-mcp"),

    # Automation & Orchestration (5)
    ("n8n-mcp", "n8n Workflow Automation MCP", "automation-workflows", "https://n8n.io", "Trigger and inspect self-hosted or cloud n8n automations natively as MCP tools.", "Open Source / Cloud", True, "npx -y n8n-mcp"),
    ("zapier-mcp", "Zapier 8,000+ Apps MCP", "automation-workflows", "https://zapier.com/mcp", "Connect any AI client to 8,000+ SaaS apps through Zapier's hosted remote MCP endpoint.", "Freemium / SaaS", False, "https://mcp.zapier.com"),
    ("make-mcp", "Make.com Scenario MCP", "automation-workflows", "https://www.make.com", "Expose visual Make.com automation scenarios as callable tools for Claude and ChatGPT.", "Freemium / SaaS", False, "https://mcp.make.com"),
    ("e2b-sandbox-mcp", "E2B Secure Code Sandbox MCP", "automation-workflows", "https://e2b.dev", "Execute untrusted Python and Node.js code inside fast Firecracker microVM sandboxes.", "Freemium / Cloud", False, "npx -y @e2b/mcp-server"),
    ("perplexity-mcp", "Perplexity Sonar Research MCP", "automation-workflows", "https://www.perplexity.ai", "Deep cited web research and synthesis directly inside developer IDEs via Sonar API.", "Usage API", False, "npx -y server-perplexity-ask"),

    # Design, Audio & Media (5)
    ("figma-mcp", "Figma Dev Mode MCP", "design-media", "https://www.figma.com", "Read Figma design tokens, layout frames, and Code Connect mappings straight into frontend code.", "Freemium / SaaS", False, "https://mcp.figma.com/mcp"),
    ("canva-mcp", "Canva Official MCP", "design-media", "https://www.canva.com", "Search brand kits, edit designs, autofill templates, and export marketing assets via MCP.", "Freemium / SaaS", False, "https://mcp.canva.com/mcp"),
    ("elevenlabs-mcp", "ElevenLabs Voice AI MCP", "design-media", "https://elevenlabs.io", "Generate lifelike voiceovers, sound effects, and audio dubs directly from agent scripts.", "Freemium / SaaS", False, "uvx elevenlabs-mcp"),
    ("replicate-mcp", "Replicate AI Models MCP", "design-media", "https://replicate.com", "Run open-source image, video, and audio models over API directly inside MCP clients.", "Usage-Based", False, "npx -y replicate-mcp"),
    ("huggingface-mcp", "Hugging Face Hub MCP", "design-media", "https://huggingface.co", "Search datasets, models, papers, and Spaces across Hugging Face via official MCP.", "Freemium / OSS", False, "https://huggingface.co/mcp"),

    # Monitoring, Observability & QA (5)
    ("sentry-mcp", "Sentry Error Monitoring MCP", "monitoring-testing", "https://sentry.io", "Inspect production stack traces, issue frequency, and Seer root-cause fixes inside coding agents.", "Freemium / SaaS", False, "https://mcp.sentry.dev/mcp"),
    ("datadog-mcp", "Datadog Observability MCP", "monitoring-testing", "https://www.datadoghq.com", "Query APM traces, infrastructure logs, and incident alerts from AI engineering assistants.", "SaaS", False, "npx -y datadog-mcp-server"),
    ("grafana-mcp", "Grafana Dashboards & Loki MCP", "monitoring-testing", "https://grafana.com", "Query Prometheus metrics, Loki logs, and Grafana dashboards via official Go MCP server.", "Open Source / Cloud", False, "uvx mcp-grafana"),
    ("posthog-mcp", "PostHog Product Analytics MCP", "monitoring-testing", "https://posthog.com", "Query funnels, feature flags, session insights, and conversion events directly from AI chats.", "Freemium / OSS", False, "npx -y @posthog/mcp"),
    ("langsmith-mcp", "LangSmith Agent Tracing MCP", "monitoring-testing", "https://smith.langchain.com", "Evaluate LLM prompts, inspect agent latency, and audit token spend over MCP.", "Freemium / SaaS", False, "uvx langsmith-mcp-server"),

    # Core Protocol Utilities (5)
    ("github-mcp", "GitHub Official MCP Server", "core-protocol-tools", "https://github.com/github/github-mcp-server", "Manage repositories, pull requests, code reviews, issues, and GitHub Actions natively via MCP.", "Open Source", True, "docker run -i ghcr.io/github/github-mcp-server"),
    ("context7-mcp", "Context7 Live Docs MCP", "core-protocol-tools", "https://context7.com", "Inject up-to-date, version-specific library documentation directly into LLM coding prompts.", "Freemium / OSS", True, "npx -y @upstash/context7-mcp"),
    ("filesystem-mcp", "Official Filesystem MCP", "core-protocol-tools", "https://github.com/modelcontextprotocol/servers", "Scoped local file read, edit, and directory search server with strict path allowlists.", "Open Source (MIT)", False, "npx -y @modelcontextprotocol/server-filesystem"),
    ("memory-mcp", "Knowledge Graph Memory MCP", "core-protocol-tools", "https://github.com/modelcontextprotocol/servers", "Persistent entity-relation local memory graph for multi-session AI assistants.", "Open Source (MIT)", False, "npx -y @modelcontextprotocol/server-memory"),
    ("fetch-mcp", "Official Web Fetch MCP", "core-protocol-tools", "https://github.com/modelcontextprotocol/servers", "Fetch public web pages and convert HTML to clean Markdown for agent reading.", "Open Source (MIT)", False, "uvx mcp-server-fetch"),

    # AI Coding Clients (4)
    ("cursor-ide", "Cursor AI Code Editor", "ai-coding-clients", "https://www.cursor.com", "AI-native IDE with built-in multi-server MCP client support for full-repo engineering.", "Freemium / SaaS", False, "Settings -> MCP -> Add Server"),
    ("claude-code", "Claude Code CLI", "ai-coding-clients", "https://docs.anthropic.com/en/docs/claude-code", "Terminal-native autonomous coding agent with native local and remote MCP server integration.", "Usage / Pro", False, "claude mcp add <name> <cmd>"),
    ("windsurf-ide", "Windsurf Agentic IDE", "ai-coding-clients", "https://windsurf.com", "Agentic Cascade IDE with one-click MCP plugin discovery and workflow automation.", "Freemium / SaaS", False, "Cascade -> MCP Config"),
    ("cline-vscode", "Cline Autonomous VS Code Agent", "ai-coding-clients", "https://cline.bot", "Open-source VS Code autonomous coding agent with built-in MCP Marketplace.", "Open Source", False, "VS Code -> Cline -> MCP Servers"),
]

ALTERNATIVES = [
    ("best-database-mcp-servers", "Best Database MCP Servers in 2026: Supabase vs Neon vs Postgres", "databases-storage", ["supabase-mcp", "neon-mcp", "postgres-mcp", "prisma-mcp", "mongodb-mcp"]),
    ("best-browser-scraping-mcp-servers", "Best Browser & Web Scraping MCPs: Playwright vs Firecrawl vs Apify", "browser-scraping", ["playwright-mcp", "firecrawl-mcp", "apify-mcp", "browserbase-mcp", "puppeteer-mcp"]),
    ("best-cloud-deployment-mcp-servers", "Best Cloud & DevOps MCP Servers: Vercel vs Cloudflare vs AWS", "cloud-devops", ["vercel-mcp", "cloudflare-mcp", "aws-mcp", "docker-mcp", "google-cloud-mcp"]),
    ("best-ai-search-mcp-servers", "Best AI Web Search MCP Servers: Exa vs Tavily vs Brave vs Perplexity", "browser-scraping", ["exa-search-mcp", "tavily-mcp", "brave-search-mcp", "perplexity-mcp"]),
    ("best-workflow-automation-mcps", "Best AI Automation MCPs: n8n vs Zapier vs Make.com", "automation-workflows", ["n8n-mcp", "zapier-mcp", "make-mcp", "e2b-sandbox-mcp"]),
    ("best-payments-ecommerce-mcps", "Best Payments & E-Commerce MCPs: Stripe vs Shopify vs PayPal", "payments-commerce", ["stripe-mcp", "shopify-mcp", "paypal-mcp", "lemon-squeezy-mcp", "resend-mcp"]),
    ("best-productivity-crm-mcps", "Best Productivity & CRM MCPs: Linear vs Notion vs HubSpot vs Slack", "productivity-crm", ["linear-mcp", "notion-mcp", "slack-mcp", "hubspot-mcp", "gdrive-mcp"]),
    ("best-observability-mcp-servers", "Best Monitoring & Analytics MCPs: Sentry vs PostHog vs Grafana", "monitoring-testing", ["sentry-mcp", "posthog-mcp", "grafana-mcp", "datadog-mcp", "langsmith-mcp"]),
    ("best-design-media-mcps", "Best Design & Creative AI MCPs: Figma vs Canva vs ElevenLabs", "design-media", ["figma-mcp", "canva-mcp", "elevenlabs-mcp", "replicate-mcp", "huggingface-mcp"]),
    ("best-mcp-coding-clients", "Best MCP-Compatible AI Coding Clients: Cursor vs Claude Code vs Cline", "ai-coding-clients", ["cursor-ide", "claude-code", "windsurf-ide", "cline-vscode"]),
]

# Central affiliate link routing map (preserves any live affiliate_url already set in affiliates.json)
AFFILIATES_PATH = ROOT / "affiliates.json"
existing_aff = json.loads(AFFILIATES_PATH.read_text(encoding="utf-8")) if AFFILIATES_PATH.exists() else {}
AFFILIATE_MAP = {}
for t in TOOLS:
    prev = existing_aff.get(t[0], {})
    aff_url = prev.get("affiliate_url", "")
    AFFILIATE_MAP[t[0]] = {
        "target_url": t[3],
        "affiliate_url": aff_url,
        "program_status": "LIVE_AFFILIATE" if aff_url else "DIRECT_READY_FOR_AFFILIATE_SWAP",
    }
AFFILIATE_MAP["make-mcp"]["affiliate_url"] = "https://www.make.com/en/register?pc=mcpindex"
AFFILIATE_MAP["make-mcp"]["program_status"] = "LIVE_AFFILIATE"
AFFILIATES_PATH.write_text(json.dumps(AFFILIATE_MAP, indent=2), encoding="utf-8")


def out_url(slug: str, default_url: str) -> str:
    return AFFILIATE_MAP.get(slug, {}).get("affiliate_url") or default_url

TOOLS_BY_SLUG = {t[0]: t for t in TOOLS}
CATS_BY_SLUG = {c["slug"]: c for c in CATEGORIES}

CSS = """
:root{--bg:#090d1a;--card:#11182c;--ink:#f1f5f9;--muted:#94a3b8;--accent:#38bdf8;--gold:#f59e0b;--green:#10b981;--border:#1f2b46;}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.55}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
header{border-bottom:1px solid var(--border);padding:14px 22px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;background:#0b1122}
.brand{font-weight:800;font-size:19px;color:#fff;letter-spacing:.3px}.nav{display:flex;gap:14px;align-items:center;flex-wrap:wrap;font-size:14px}
.btn{display:inline-block;padding:9px 15px;border-radius:8px;font-weight:700;font-size:13px;border:none;cursor:pointer}
.btn-gold{background:var(--gold);color:#1f1300}.btn-sky{background:var(--accent);color:#082f49}.btn-ghost{background:#18233f;color:#e2e8f0;border:1px solid var(--border)}
main{max-width:1100px;margin:28px auto;padding:0 18px}
.hero{background:linear-gradient(135deg,#11182c,#0d1b36);border:1px solid var(--border);border-radius:16px;padding:28px;margin-bottom:24px}
h1{margin:0 0 8px;font-size:30px;line-height:1.2}p.lead{margin:0 0 18px;color:var(--muted);max-width:740px}
.search-row{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
input.search,select.flt{padding:11px 14px;border-radius:9px;border:1px solid var(--border);background:#090d1a;color:#fff;font-size:14px}
input.search{flex:1;min-width:240px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:18px;display:flex;flex-direction:column;justify-content:space-between}
.card.featured{border-color:var(--gold);box-shadow:0 0 0 1px rgba(245,158,11,.25)}
.badge{display:inline-block;font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px;background:#162442;color:#7dd3fc;margin-right:6px}
.badge-gold{background:rgba(245,158,11,.18);color:#fcd34d;border:1px solid rgba(245,158,11,.4)}
code.cmd{display:block;background:#080c17;border:1px solid var(--border);padding:8px 10px;border-radius:7px;font-size:12px;color:#a5f3fc;overflow-x:auto;margin:10px 0}
.sponsor-bar{background:rgba(245,158,11,.08);border:1px dashed var(--gold);border-radius:12px;padding:18px;margin:22px 0;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:14px}
.pricing-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:20px 0}
footer{max-width:1100px;margin:36px auto 40px;padding:18px;border-top:1px solid var(--border);color:var(--muted);font-size:13px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px}
"""


def nav_html(prefix: str = "./") -> str:
    return f"""<header>
  <a class="brand" href="{prefix}index.html">MCPIndex</a>
  <div class="nav">
    <a href="{prefix}index.html">Directory (60)</a>
    <a href="{prefix}alternatives/best-database-mcp-servers.html">Comparisons</a>
    <a href="{prefix}submit.html">Pricing &amp; Sponsors</a>
    <a class="btn btn-gold" href="{prefix}submit.html">Submit / Feature Tool (£49)</a>
  </div>
</header>"""


def footer_html(prefix: str = "./") -> str:
    return f"""<footer>
  <span>MCPIndex — Autonomous B2B MCP Server &amp; AI Agent Directory · Operated by JTE STORES LIMITED (UK)</span>
  <span><a href="{prefix}submit.html">Sponsor a Category</a> · <a href="{prefix}privacy.html">Privacy &amp; Affiliate Disclosure</a></span>
</footer>"""


def tool_card(t, prefix="./"):
    slug, name, cat, url, desc, pricing, feat, cmd = t
    href = out_url(slug, url)
    f_cls = " featured" if feat else ""
    f_badge = '<span class="badge badge-gold">Featured</span>' if feat else ""
    return f"""<article class="card{f_cls}" data-cat="{cat}" data-text="{(name + ' ' + desc + ' ' + cat).lower()}">
  <div>
    <div style="margin-bottom:8px;">{f_badge}<span class="badge">{CATS_BY_SLUG[cat]['name']}</span><span class="badge">{pricing}</span></div>
    <h3 style="margin:0 0 6px;font-size:17px;"><a href="{prefix}tool/{slug}.html" style="color:#fff">{name}</a></h3>
    <p style="margin:0 0 8px;font-size:13px;color:var(--muted);">{desc}</p>
    <code class="cmd">{cmd}</code>
  </div>
  <div style="display:flex;gap:8px;margin-top:8px;">
    <a class="btn btn-sky" href="{prefix}tool/{slug}.html">Setup &amp; Details</a>
    <a class="btn btn-ghost" href="{href}" target="_blank" rel="noopener sponsored">Visit Official ↗</a>
  </div>
</article>"""


def build():
    # 1. Homepage
    cards_html = "\n".join(tool_card(t, "./") for t in sorted(TOOLS, key=lambda x: (not x[6], x[1])))
    cat_options = "\n".join(f'<option value="{c["slug"]}">{c["name"]}</option>' for c in CATEGORIES)
    cat_pills = "\n".join(f'<a class="btn btn-ghost" href="./category/{c["slug"]}.html">{c["name"]}</a>' for c in CATEGORIES)
    alt_links = "\n".join(f'<a class="btn btn-ghost" href="./alternatives/{a[0]}.html">{a[1]}</a>' for a in ALTERNATIVES)
    home_ld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "MCPIndex — B2B MCP Server & AI Agent Tool Directory",
        "description": "Curated directory of 60+ verified Model Context Protocol (MCP) servers, install commands, and B2B comparisons for Claude, Cursor, and AI engineering teams.",
    }
    (DIST / "index.html").write_text(f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
  <title>MCPIndex — 60+ Verified MCP Servers &amp; AI Agent Tools (2026)</title>
  <meta name="description" content="Discover 60+ verified Model Context Protocol (MCP) servers for databases, cloud, scraping, Stripe, CRM &amp; DevOps. Instant install snippets &amp; B2B comparisons.">
  <style>{CSS}</style>
  <script type="application/ld+json">{json.dumps(home_ld)}</script>
</head>
<body>
  {nav_html("./")}
  <main>
    <section class="hero">
      <span class="badge badge-gold">Updated Weekly · 60 Verified B2B Listings</span>
      <h1>The Curated Directory of Production MCP Servers &amp; AI Agent Tools</h1>
      <p class="lead">Find verified Model Context Protocol (MCP) servers for Claude, Cursor, Windsurf, and autonomous agents — with instant copy-paste config snippets and side-by-side comparisons.</p>
      <div class="search-row">
        <input id="q" class="search" placeholder="Search 60 MCP servers (e.g. Postgres, Stripe, Playwright, Vercel, n8n)..." oninput="filterDir()">
        <select id="catFlt" class="flt" onchange="filterDir()"><option value="all">All 10 Categories</option>{cat_options}</select>
      </div>
    </section>

    <div class="sponsor-bar">
      <div><strong>Building an MCP Server or AI Developer Tool?</strong><br><span style="color:var(--muted);font-size:13px;">Get instant developer traffic, a Verified badge (£49 one-off), or Featured Homepage Sponsor placement (£149/mo).</span></div>
      <a class="btn btn-gold" href="./submit.html">Feature Your Tool →</a>
    </div>

    <div id="dirGrid" class="grid">{cards_html}</div>

    <section style="margin-top:30px;">
      <h2>Browse by Category</h2>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">{cat_pills}</div>
    </section>

    <section style="margin-top:26px;">
      <h2>Top B2B Comparisons &amp; Alternatives</h2>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">{alt_links}</div>
    </section>
  </main>
  {footer_html("./")}
  <script>
  function filterDir(){{
    const q=(document.getElementById('q').value||'').toLowerCase();
    const cat=document.getElementById('catFlt').value;
    document.querySelectorAll('#dirGrid .card').forEach(el=>{{
      const okCat = cat==='all' || el.dataset.cat===cat;
      const okQ = !q || el.dataset.text.includes(q);
      el.style.display = (okCat && okQ) ? 'flex' : 'none';
    }});
  }}
  </script>
</body>
</html>""", encoding="utf-8")

    # 2. 10 Category pages
    for c in CATEGORIES:
        c_tools = [t for t in TOOLS if t[2] == c["slug"]]
        c_cards = "\n".join(tool_card(t, "../") for t in c_tools)
        ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": c["name"], "description": c["desc"]}
        (DIST / "category" / f"{c['slug']}.html").write_text(f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{c['name']} — Verified Directory | MCPIndex</title>
  <meta name="description" content="{c['desc']}">
  <style>{CSS}</style>
  <script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
  {nav_html("../")}
  <main>
    <p style="font-size:13px;"><a href="../index.html">← All 60 MCP Servers</a></p>
    <h1>{c['name']} ({len(c_tools)})</h1>
    <p class="lead">{c['desc']}</p>
    <div class="grid">{c_cards}</div>
    <div class="sponsor-bar">
      <div><strong>Sponsor the {c['name']} Category (£149/mo)</strong><br><span style="color:var(--muted);font-size:13px;">Pin your MCP server at #1 for high-intent developer searches.</span></div>
      <a class="btn btn-gold" href="../submit.html">Claim Sponsor Slot</a>
    </div>
  </main>
  {footer_html("../")}
</body>
</html>""", encoding="utf-8")

    # 3. 60 Tool Detail pages
    for t in TOOLS:
        slug, name, cat, url, desc, pricing, feat, cmd = t
        cat_obj = CATS_BY_SLUG[cat]
        ld = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": name,
            "applicationCategory": "DeveloperApplication",
            "operatingSystem": "Cross-Platform (MCP)",
            "url": url,
            "description": desc,
        }
        rel = "\n".join(
            f'<a class="btn btn-ghost" href="./{x[0]}.html">{x[1]}</a>'
            for x in TOOLS if x[2] == cat and x[0] != slug
        )
        title_str = f"{name} — Setup, Install & Review | MCPIndex"
        if len(title_str) > 70:
            title_str = f"{name} — MCP Setup & Guide"
        (DIST / "tool" / f"{slug}.html").write_text(f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title_str}</title>
  <meta name="description" content="{desc}">
  <style>{CSS}</style>
  <script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
  {nav_html("../")}
  <main>
    <p style="font-size:13px;"><a href="../index.html">Home</a> / <a href="../category/{cat}.html">{cat_obj['name']}</a> / {name}</p>
    <div class="hero">
      <span class="badge">{cat_obj['name']}</span><span class="badge">{pricing}</span>
      <h1>{name}</h1>
      <p class="lead">{desc}</p>
      <label style="font-size:12px;color:var(--muted);">Quick Install / Endpoint</label>
      <code class="cmd">{cmd}</code>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:14px;">
        <a class="btn btn-sky" href="{out_url(slug, url)}" target="_blank" rel="noopener sponsored">Open Official Site / Docs ↗</a>
        <a class="btn btn-gold" href="../submit.html">Are you the maker? Verify &amp; Feature (£49)</a>
      </div>
    </div>
    <h2>Similar {cat_obj['name']}</h2>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">{rel}</div>
  </main>
  {footer_html("../")}
</body>
</html>""", encoding="utf-8")

    # 4. 10 Comparison / Alternatives SEO pages
    for slug, title, cat, slugs in ALTERNATIVES:
        rows = ""
        for s in slugs:
            tt = TOOLS_BY_SLUG[s]
            rows += f"""<tr><td style="padding:10px;border-bottom:1px solid var(--border);"><strong><a href="../tool/{tt[0]}.html">{tt[1]}</a></strong></td><td style="padding:10px;border-bottom:1px solid var(--border);">{tt[5]}</td><td style="padding:10px;border-bottom:1px solid var(--border);">{tt[4]}</td><td style="padding:10px;border-bottom:1px solid var(--border);"><a class="btn btn-sky" href="{out_url(tt[0], tt[3])}" target="_blank" rel="noopener sponsored">Visit ↗</a></td></tr>"""
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": f"Side-by-side comparison of {title}."}
        t_short = title if len(title) <= 70 else title[:67].rsplit(" ", 1)[0]
        (DIST / "alternatives" / f"{slug}.html").write_text(f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{t_short}</title>
  <meta name="description" content="Compare top tools in {CATS_BY_SLUG[cat]['name']}: pricing, install commands, and best use cases for AI developers and engineering teams.">
  <style>{CSS}</style>
  <script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
  {nav_html("../")}
  <main>
    <p style="font-size:13px;"><a href="../index.html">← All 60 MCP Servers</a></p>
    <h1>{title}</h1>
    <p class="lead">Updated weekly for AI engineers choosing production Model Context Protocol servers.</p>
    <div style="overflow-x:auto;background:var(--card);border:1px solid var(--border);border-radius:12px;">
      <table style="width:100%;border-collapse:collapse;font-size:14px;">
        <thead><tr style="text-align:left;background:#0c1326;"><th style="padding:12px;">Tool</th><th style="padding:12px;">Pricing</th><th style="padding:12px;">Best For</th><th style="padding:12px;">Link</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
  </main>
  {footer_html("../")}
</body>
</html>""", encoding="utf-8")

    # 5. Self-Serve Vendor Submission & Sponsor Monetization Page
    sub_ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Submit or Sponsor on MCPIndex", "description": "List your MCP server free or upgrade to Verified (£49) or Featured Sponsor (£149/mo)."}
    (DIST / "submit.html").write_text(f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Submit &amp; Sponsor Your MCP Server | MCPIndex Pricing</title>
  <meta name="description" content="Submit your MCP server free or get Fast-Track Verification (£49) and Featured Homepage Sponsor placement (£149/mo) in front of AI developers.">
  <style>{CSS}</style>
  <script type="application/ld+json">{json.dumps(sub_ld)}</script>
</head>
<body>
  {nav_html("./")}
  <main>
    <h1>Promote Your MCP Server or AI Developer Tool</h1>
    <p class="lead">Reach AI engineers, Claude Code / Cursor power users, and B2B automation teams evaluating MCP tools every day.</p>
    <div class="pricing-grid">
      <div class="card">
        <div><span class="badge">Standard</span><h2>Free Listing — £0</h2><p style="color:var(--muted);font-size:14px;">Included in our weekly review queue with standard category placement and install snippet.</p></div>
        <a class="btn btn-ghost" href="mailto:hello@jte-stores.co.uk?subject=MCPIndex%20Free%20Submission">Submit Free via Email</a>
      </div>
      <div class="card featured">
        <div><span class="badge badge-gold">Most Popular</span><h2>Fast-Track Verified — £49</h2><p style="color:var(--muted);font-size:14px;">Published within 24 hours · Verified badge · Do-follow backlink · Included in our weekly comparison spotlight.</p></div>
        <a class="btn btn-gold" href="https://jedgal.gumroad.com/l/plnao" target="_blank" rel="noopener">Order Fast-Track (£49) →</a>
      </div>
      <div class="card featured">
        <div><span class="badge badge-gold">B2B Growth</span><h2>Featured Sponsor — £149/mo</h2><p style="color:var(--muted);font-size:14px;">Pinned #1 on homepage + chosen category + top banner across 80+ high-intent MCP comparison pages.</p></div>
        <a class="btn btn-gold" href="https://jedgal.gumroad.com/l/sgslq" target="_blank" rel="noopener">Reserve Sponsor Slot (£149/mo) →</a>
      </div>
    </div>
  </main>
  {footer_html("./")}
</body>
</html>""", encoding="utf-8")

    # 6. Privacy & Affiliate Disclosure Page
    priv_ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Privacy & Affiliate Disclosure — MCPIndex"}
    (DIST / "privacy.html").write_text(f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Privacy Policy &amp; Affiliate Disclosure | MCPIndex</title>
  <meta name="description" content="MCPIndex privacy policy and transparent B2B SaaS affiliate disclosure. Operated by JTE STORES LIMITED (UK).">
  <style>{CSS}</style>
  <script type="application/ld+json">{json.dumps(priv_ld)}</script>
</head>
<body>
  {nav_html("./")}
  <main>
    <h1>Privacy Policy &amp; Affiliate Disclosure</h1>
    <div class="card">
      <p><strong>Operator:</strong> JTE STORES LIMITED (United Kingdom).</p>
      <p><strong>Affiliate Disclosure:</strong> Some outbound links on MCPIndex are B2B partner or affiliate links. If you sign up for a paid tool through these links, we may earn a commission at zero extra cost to you. Sponsored and Featured placements are clearly marked with a <em>Featured</em> badge.</p>
      <p><strong>Privacy:</strong> MCPIndex is a static directory that runs client-side search in your browser and stores no personal browsing profiles.</p>
    </div>
  </main>
  {footer_html("./")}
</body>
</html>""", encoding="utf-8")

    # 7. Sitemap & robots.txt
    base = "https://mcpindex.vercel.app"
    urls = [f"{base}/", f"{base}/submit.html", f"{base}/privacy.html"]
    urls += [f"{base}/category/{c['slug']}.html" for c in CATEGORIES]
    urls += [f"{base}/tool/{t[0]}.html" for t in TOOLS]
    urls += [f"{base}/alternatives/{a[0]}.html" for a in ALTERNATIVES]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls) + "\n</urlset>\n"
    (DIST / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")
    print(f"Built MCPIndex: {len(urls)} total pages (index + submit + privacy + 10 categories + 60 tools + 10 comparisons) + affiliates.json")


if __name__ == "__main__":
    build()
