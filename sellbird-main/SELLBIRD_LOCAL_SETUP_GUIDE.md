# Sellbird — Complete Local Setup Guide for Windows VS Code

Generated: 2026-12-15

## 1. What you are installing

Sellbird is an open-source, locally running outreach platform. It discovers prospects, trains itself on a product, drafts cold emails, sends through a mailbox you authorize, reads replies, and provides a local dashboard.

This guide assumes VS Code on Windows and Claude Pro or Max with Claude Code CLI.

## 2. Requirements

Before starting, install and verify:

- Windows 10 or Windows 11
- Python 3.11 or newer
- Claude Pro or Max
- Claude Code CLI
- One mailbox: Gmail/Google Workspace, Microsoft 365, or SMTP/IMAP
- Email verification: Reoon is strongly recommended
- Optional warmup: TrulyInbox

Check Python and Claude:

```powershell
py -0p
py -3.11 --version
claude --version
claude login
```

If Python 3.11 or newer is not listed, install it from python.org or the Microsoft Store. Reopen VS Code after installation.

## 3. Open the project in VS Code

Open the folder:

`C:\Users\MohdMubeen\OneDrive - NetCom Learning\Desktop\sellbird-main`

In VS Code: **File > Open Folder**, select `sellbird-main`, then open a terminal:

**Terminal > New Terminal**

Move to the workspace if needed:

```powershell
cd "C:\Users\MohdMubeen\OneDrive - NetCom Learning\Desktop\sellbird-main"
Get-Location
```

You should be in the folder containing `sellbird.yaml`, `pyproject.toml`, and the `sellbird` folder.

## 4. Create the Python virtual environment

Use Python 3.11 or newer:

```powershell
py -3.11 -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Your prompt should begin with `(.venv)`.

If PowerShell says scripts are disabled, allow scripts only for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Confirm the virtual environment:

```powershell
python --version
where.exe python
```

The `python` path should end in `\.venv\Scripts\python.exe`.

## 5. Install Sellbird

Upgrade pip, install the package in editable mode, and install the Chromium browser used by optional browser features:

```powershell
python -m pip install --upgrade pip
python -m pip install -e .
python -m playwright install chromium
```

Verify the command:

```powershell
sellbird --help
sellbird status --check
```

If `sellbird` is not recognized, activate `.venv` again and run:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
where.exe sellbird
```

## 6. Create the environment file

Copy the credential template:

```powershell
Copy-Item .env.example .env
```

Open it in VS Code:

```powershell
code .env
```

Never paste secrets into source control or commits. `.env` is intended to remain local.

## 7. Choose an email provider

### Gmail or Google Workspace — recommended

1. Open Google Cloud Console.
2. Create a project.
3. Enable the Gmail API.
4. Create an OAuth Client ID.
5. Choose **Desktop app**.
6. Copy the Client ID and Client Secret into `.env`:

```text
GMAIL_CLIENT_ID=your-client-id
GMAIL_CLIENT_SECRET=your-client-secret
```

Set this in `sellbird.yaml`:

```yaml
channels:
  email:
    enabled: true
    provider: gmail
    require_approval: true
```

Authenticate and test:

```powershell
sellbird gmail auth
sellbird gmail test
```

Use a dedicated secondary sending domain, not a main business domain. Configure SPF, DKIM, and DMARC for that domain. Set up warmup before cold outreach.

### Microsoft 365 / Outlook

Create an Entra/Microsoft 365 public-client app registration with a redirect URI:

```text
http://localhost:8766
```

Put these values in `.env`:

```text
M365_CLIENT_ID=your-client-id
M365_TENANT_ID=your-tenant-id
```

Set `provider: microsoft` in `sellbird.yaml`, then run:

```powershell
sellbird microsoft auth
sellbird microsoft test
```

The exact setup and permissions are documented in `docs/microsoft365.md`.

### SMTP + IMAP

Add a mailbox's SMTP and IMAP credentials to `.env`:

```text
SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_USERNAME=your-address@example.com
SMTP_PASSWORD=your-password

IMAP_HOST=imap.example.com
IMAP_PORT=993
IMAP_USERNAME=your-address@example.com
IMAP_PASSWORD=your-password
```

Set `provider: smtp` in `sellbird.yaml`.

Test credentials using the mailbox provider's instructions before enabling sending.

### Legacy Instantly

This is optional and not recommended for first setup:

```text
INSTANTLY_API_KEY=your-key
```

Set `provider: instantly` in `sellbird.yaml`. API access may require Instantly's applicable paid plan.

## 8. Add email verification

Without verification, found addresses are marked `guess` and cannot be sent.

Reoon is recommended for an initial free setup. Add any one verifier key to `.env`:

```text
REOON_API_KEY=your-reoon-key
```

Additional options:

```text
ZEROBOUNCE_API_KEY=your-zerobounce-key
HUNTER_API_KEY=your-hunter-key
```

With more than one key, the project can route catch-all addresses and domain searches appropriately.

## 9. Optional discovery credentials

The default OpenStreetMap discovery source needs no key:

```powershell
sellbird discover
```

Optional providers can be added to `.env`:

```text
DATAFORSEO_LOGIN=
DATAFORSEO_PASSWORD=
SERPER_API_KEY=
TINYFISH_API_KEY=
SCAVIO_API_KEY=
HUNTER_API_KEY=
```

Review available providers and prices before using paid discovery:

```powershell
sellbird discover --providers
sellbird discover --estimate
```

## 10. Train Sellbird on your product

Edit only when you want manual setup. The recommended option is website training:

```powershell
sellbird train https://your-company.com
```

This generates or updates local configuration and knowledge files, including `sellbird.local.yaml` and product skills.

Until product training is complete, the default `sellbird.yaml` contains placeholder values such as `Your Company`, `Your Product`, and `Your Company` titles.

Sellbird's setup flow can also train manually by asking for:

- Company name
- Product or service name
- Product description
- Pricing
- Top benefits
- Ideal customer industries
- Company sizes
- Buyer titles and geography
- Sender name and email
- Tone
- Objections and responses
- Primary offer
- Low-commitment offer
- Goal: reply, trial, or meeting
- Booking method and URL
- Meeting duration and owner

## 11. Set the offer deliberately

A good first-email offer is specific, useful, and deliverable within a few days. Use offers like:

- A written plan
- A homepage audit
- A mockup
- A shortlist
- A short implementation diagnostic

Avoid a discount, an unspecified call, or a generic demo as the primary offer.

The offer is stored in the product configuration. Before changing it, use the project offer tools or dashboard **Set up > Your company > Your offer**.

## 12. Configure safe sending defaults

Start with approval mode enabled:

```yaml
channels:
  email:
    require_approval: true
    max_daily_sends: 50
    send_to_risky: false

usage:
  max_daily_claude_percent: 80
  heartbeat_interval_minutes: 15
  quiet_hours:
    start: "22:00"
    end: "07:00"
    timezone: "America/New_York"

compliance:
  postal_address: ""
  do_not_contact: []
```

Keep `require_approval: true` while learning the system. Do not enable autopilot yourself unless the user explicitly requests it.

The send gate also stops on:

- Replies
- Opt-outs
- Daily send limits
- Email verification failures
- Risky/catch-all addresses when disabled
- Bounce limits
- External domains or phone numbers while autopilot is enabled
- Never-contact entries

## 13. Confirm which signals are active

Review signal categories:

```powershell
sellbird signals
```

Enable free signals:

```powershell
sellbird signals --confirm free
```

Enable specific signals only when appropriate:

```powershell
sellbird signals --confirm SERP_RANK,MAPS_RANK
```

No signal should be assumed active until a human confirms it.

## 14. Find initial businesses

Start with the free source:

```powershell
sellbird discover
```

Before a paid provider, run:

```powershell
sellbird discover --estimate
```

Only run a paid provider after checking the projected cost and setting a spend limit:

```powershell
sellbird discover --provider dataforseo_listings --max-spend 2.00
```

For examples of configured discovery presets:

```powershell
sellbird discover --preset yc --provider serper
sellbird discover --preset hiring --provider serper
sellbird discover --preset accelerator --provider serper
sellbird discover --preset funding --provider serper
```

Paid discovery is optional. The default OpenStreetMap source is a good initial test but may have thin coverage for small service businesses or service-area trades.

## 15. Warm the sending mailbox

A new mailbox generally needs a warmup period of 2–4 weeks before cold email.

Check readiness:

```powershell
sellbird warmup
sellbird warmup your-sending-domain.com
sellbird trulyinbox
```

If TrulyInbox is not already connected:

```powershell
sellbird trulyinbox connect
```

This asks for TrulyInbox workspace access. Keep API keys private and do not paste them into chat or source control.

If you use another warmup provider:

```powershell
sellbird trulyinbox other
```

## 16. Check deliverability DNS

Use Sellbird's email records tool or the dashboard:

```powershell
sellbird warmup
```

The dashboard's Email records section shows MX, SPF, DKIM, and DMARC status. Sellbird does not edit DNS for you; change records with the domain provider.

## 17. Start the dashboard

Open it from VS Code:

```powershell
sellbird dashboard
```

The terminal prints a private URL beginning with:

```text
http://127.0.0.1:5555/#token=...
```

Open that exact local link in a browser. The dashboard is protected by a private token. Do not publish or share the token.

Useful dashboard sections:

- Today
- Outbound
- Waiting for you
- Replies
- Find businesses
- People
- Companies
- Calendar
- Numbers
- Set up
- Email records
- Warmup
- Product and offer
- Sending settings
- Signals
- Agent activity

## 18. Start the Sellbird loop

Keep the virtual environment activated and run:

```powershell
sellbird run
```

The process runs cycles approximately every configured heartbeat interval. Run this in a dedicated VS Code terminal and leave it open.

Stop it with `Ctrl+C`.

In one terminal:

```powershell
.\.venv\Scripts\Activate.ps1
sellbird dashboard
```

In a second terminal:

```powershell
.\.venv\Scripts\Activate.ps1
sellbird run
```

## 19. Optional Claude Code agent connection

This adds Sellbird to Claude Code and can also expose it to compatible Claude Desktop or Codex installations:

```powershell
sellbird connect
```

Review the proposed configuration change and only accept it if wanted.

To connect Claude Code only:

```powershell
sellbird connect claude
```

To remove Sellbird connections:

```powershell
sellbird connect --remove
```

ChatGPT web and `claude.ai` cannot reach a local PC Sellbird directly; use a supported local agent such as Claude Code or Claude Desktop.

## 20. Optional cold-email compliance check

The Precleared integration is optional.

Add this configuration under `compliance.precleared`:

```yaml
precleared:
  enabled: true
  sender_country: "US"
  address_source: "unknown"
  prospect_country: "US"
```

Use a supported Precleared two-letter sender country. Then add a key:

```powershell
sellbird precleared-key --email you@example.com
```

Or place `PRECLEARED_API_KEY` in `.env`. Any result that is not `ok_to_email` holds the draft in the Outbox.

## 21. Verify the installation

Run these checks:

```powershell
python --version
sellbird --help
sellbird status
sellbird warmup
sellbird signals
sellbird discover --estimate
```

At this stage, a successful setup should have:

- A working virtual environment
- `.env` with at least one mailbox provider
- An email verifier when sending verified addresses
- Product training rather than placeholder values
- The mailbox authenticated
- `require_approval: true`
- Signals explicitly confirmed
- A local dashboard accessible at `127.0.0.1:5555`
- The heartbeat process running

## 22. Everyday commands

```powershell
sellbird dashboard       # Open or print the private dashboard URL
sellbird run             # Start the continuous heartbeat loop
sellbird status          # Show pipeline status
sellbird usage           # Show Claude quota usage
sellbird outbox          # Review queued drafts
sellbird signals         # Review signal catalog
sellbird discover        # Find businesses using the default source
sellbird warmup          # Check mailbox warmup and DNS readiness
sellbird export          # Export verified prospects to CSV
sellbird companies       # Export company register
sellbird sending pause   # Stop all outbound sending
sellbird sending resume  # Resume outbound sending
```

## 23. Import a personal prospect list

CSV imports do not email anyone automatically:

```powershell
sellbird import people.csv
```

The CSV must contain an `email` header. Optional columns include name, title, company, and phone.

Every address is checked according to project rules. Addresses on the never-email list remain excluded.

## 24. Common Windows issues

### `sellbird` is not recognized

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
sellbird --help
```

### PowerShell blocks activation

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Module not found

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -c "import sellbird; print(sellbird.__file__)"
```

### Gmail authentication fails

- Confirm the OAuth client is a Desktop app
- Confirm `.env` contains the correct client ID and secret
- Re-run `sellbird gmail auth`
- Confirm the Gmail API is enabled

### SMTP authentication fails

- Confirm IMAP and SMTP are enabled
- Confirm port numbers
- Use an app password if the mailbox provider requires it
- Confirm credentials in `.env`

### Dashboard does not open

```powershell
sellbird dashboard --url
sellbird dashboard
```

Do not print or publish the full token in public documentation or commit messages.

### Claude CLI fails

```powershell
claude login
claude --version
sellbird status --check
```

Ensure an active Claude Pro or Max account is available.

### No verified addresses

- Add Reoon, ZeroBounce, or Hunter
- Confirm the verifier key
- Review company domains and employee-address patterns
- Keep `send_to_risky: false`

## 25. Safe operating checklist

Before any real outreach:

- [ ] Confirm this is my mailbox and sending domain
- [ ] Confirm SPF, DKIM, and DMARC
- [ ] Confirm warmup is complete
- [ ] Confirm email verification is configured
- [ ] Confirm product details are accurate
- [ ] Confirm the offer can be delivered
- [ ] Confirm approval mode remains enabled
- [ ] Confirm the daily send limit
- [ ] Confirm quiet hours
- [ ] Confirm opt-out text and postal address requirements
- [ ] Review every first email draft
- [ ] Check draft facts on the prospect's real website
- [ ] Review the Outbox individually
- [ ] Never approve or send until ready

## 26. Stop Sellbird

In the terminal running the heartbeat:

```text
Ctrl+C
```

To stop outbound sending immediately:

```powershell
sellbird sending pause
```

To resume:

```powershell
sellbird sending resume
```

## 27. Summary command sequence

```powershell
cd "C:\Users\MohdMubeen\OneDrive - NetCom Learning\Desktop\sellbird-main"
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
python -m playwright install chromium
Copy-Item .env.example .env
code .env
sellbird gmail auth
sellbird gmail test
sellbird train https://your-company.com
sellbird signals --confirm free
sellbird discover
sellbird warmup
sellbird dashboard
sellbird run
```
