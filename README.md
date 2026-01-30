# Digital FTEs – Bronze Tier (Foundation)

A minimal, local implementation of a Digital AI Employee that demonstrates autonomous file processing with perception, reasoning, action, and memory.

---

## What is a Digital FTE?

A Digital FTE (Full-Time Employee) is an AI system that operates autonomously within a defined workspace. Unlike a chatbot that only responds when prompted, a Digital FTE:

- **Perceives** its environment (watches for new files)
- **Reasons** about what needs to be done (reads instructions, summarizes tasks)
- **Acts** on its own (processes files, creates outputs)
- **Remembers** what it has done (logs activity, maintains state)

Think of it as an AI coworker that monitors a shared folder and handles incoming work without being asked.

---

## Bronze Tier Goal

The Bronze Tier proves that a Digital FTE can perform the four core capabilities:

| Capability | How It's Demonstrated |
|------------|----------------------|
| **Perception** | Filesystem watcher detects new files in Inbox |
| **Reasoning** | Reads Company Handbook rules, summarizes tasks before acting |
| **Action** | Creates action items, processes files, moves completed work |
| **Memory** | Updates Dashboard with activity log, preserves all files in Done |

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    AI_Employee_Vault                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│   ┌─────────┐    ┌─────────────┐    ┌──────────────┐       │
│   │  Inbox  │───>│   Watcher   │───>│ Needs_Action │       │
│   └─────────┘    └─────────────┘    └──────────────┘       │
│        │                                    │               │
│        │         filesystem_watcher.py      │               │
│        │                                    ▼               │
│        │                            ┌─────────────┐         │
│        │                            │ Claude Code │         │
│        │                            │ (processes) │         │
│        │                            └─────────────┘         │
│        │                                    │               │
│        │                                    ▼               │
│        │         ┌──────────────────────────────────┐      │
│        │         │  Done  │  Dashboard.md updated   │      │
│        │         └──────────────────────────────────┘      │
│        │                                                    │
│        └──── Company_Handbook.md (rules for AI behavior)   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Flow:**
1. New file arrives in `Inbox/`
2. `filesystem_watcher.py` detects it and creates an action item in `Needs_Action/`
3. Claude Code reads the action item, processes it according to `Company_Handbook.md`
4. Completed work is moved to `Done/`, and `Dashboard.md` is updated

---

## Folder Structure

```
Digital_FTE/
├── filesystem_watcher.py      # Python script that monitors Inbox
├── README.md                  # This file
├── .gitignore                 # Excludes venv, cache, secrets
├── venv/                      # Python virtual environment (not committed)
└── AI_Employee_Vault/         # Obsidian vault (AI workspace)
    ├── Inbox/                 # Drop files here for processing
    ├── Needs_Action/          # Pending tasks created by watcher
    ├── Done/                  # Completed and archived tasks
    ├── Company_Handbook.md    # Rules the AI must follow
    └── Dashboard.md           # Activity log and status
```

### Purpose of Each Component

| Component | Purpose |
|-----------|---------|
| `filesystem_watcher.py` | Monitors Inbox and creates action items automatically |
| `AI_Employee_Vault/` | The AI's workspace, viewable in Obsidian |
| `Inbox/` | Entry point for new work; drop files here |
| `Needs_Action/` | Queue of tasks waiting to be processed |
| `Done/` | Archive of completed tasks with summaries |
| `Company_Handbook.md` | Behavioral rules for the AI (never delete, summarize first, etc.) |
| `Dashboard.md` | Running log of all AI activity |
| `venv/` | Python dependencies (local only, not committed) |

---

## How It Works (Step-by-Step)

### Step 1: File Enters Inbox
A user (or another system) drops a file into `AI_Employee_Vault/Inbox/`.

### Step 2: Watcher Detects It
`filesystem_watcher.py` is running in the background. When it sees a new file, it immediately creates a corresponding Markdown file in `Needs_Action/` with:
- Original filename
- Timestamp
- Status: Pending

### Step 3: Task Is Created
The new file in `Needs_Action/` serves as a work ticket. It contains metadata about what was detected and when.

### Step 4: Claude Processes It
Claude Code (or the AI operator) reads files in `Needs_Action/`, following the rules in `Company_Handbook.md`:
- Summarize the task
- Perform the required action
- Mark the task as completed

### Step 5: Completion Is Logged
- The processed file is moved to `Done/` with a completion timestamp
- `Dashboard.md` is updated with an activity log entry

---

## How to Run (Local)

### Prerequisites
- Python 3.10+
- Obsidian (optional, for viewing the vault)

### Setup

```bash
# Navigate to project directory
cd Digital_FTE

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install watchdog
```

### Run the Watcher

```bash
# With venv activated
python3 filesystem_watcher.py

# Or directly
./venv/bin/python filesystem_watcher.py
```

The watcher will print:
```
Watching: /path/to/AI_Employee_Vault/Inbox
Press Ctrl+C to stop.
```

---

## How to Test

1. **Start the watcher** (see above)

2. **Open a new terminal** and create a test file:
   ```bash
   echo "Process this report" > AI_Employee_Vault/Inbox/quarterly_report.txt
   ```

3. **Observe the watcher output**:
   ```
   [2026-01-30 10:00:00] Created: action_quarterly_report.md
   ```

4. **Check `Needs_Action/`** – a new Markdown file should appear

5. **Process with Claude Code** – read the file, summarize, mark complete, move to Done

6. **Verify `Dashboard.md`** – activity should be logged

---

## Bronze Tier Completion Criteria

The Bronze Tier is complete when:

- [ ] `filesystem_watcher.py` runs without errors
- [ ] New files in `Inbox/` automatically generate action items in `Needs_Action/`
- [ ] Action items contain correct metadata (filename, timestamp)
- [ ] Claude Code can process items following `Company_Handbook.md` rules
- [ ] Processed items are moved to `Done/` with completion status
- [ ] `Dashboard.md` reflects all activity
- [ ] Everything runs locally (no cloud, no external APIs)

---

## Limitations (Intentional)

The Bronze Tier intentionally excludes:

| Feature | Reason |
|---------|--------|
| MCP Servers | Keeping infrastructure minimal |
| Cloud APIs | Must work fully offline |
| Scheduling/Cron | User manually starts the watcher |
| Auto-processing | Claude is invoked manually, not triggered |
| Multi-vault support | Single workspace focus |

These constraints ensure the foundation is solid before adding complexity.

---

## Next Steps (Silver Tier)

The Silver Tier will add:

- **Planning**: AI proposes actions before executing
- **Approval loops**: Human confirms before changes are made
- **Governance**: Audit trails and permission controls
- **Richer context**: AI reads multiple files to inform decisions

---

## License

MIT

---

*Built for the Digital FTE Hackathon – Bronze Tier*
