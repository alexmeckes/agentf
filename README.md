# Advanced Claude Code: Subagents, Hooks, Skills & Plugins

An interactive repository demonstrating advanced Claude Code features with working examples.

## 🎯 Quick Start

**New to advanced features?** Start here:

1. Try the [sample application](./sample-app/) - A working task management API
2. Run `/setup` to see hooks in action
3. Ask Claude to "create a new API endpoint" to trigger skills automatically
4. Explore [practical examples](#practical-examples) below

**Want to dive deep?** Read the [full presentation](#full-presentation) below.

---

## Table of Contents

- [Quick Decision Guide](#quick-decision-guide)
- [Repository Structure](#repository-structure)
- [Practical Examples](#practical-examples)
- [Full Presentation](#full-presentation)
  - [Subagents](#subagents)
  - [Hooks](#hooks)
  - [Slash Commands](#slash-commands)
  - [Skills](#skills)
  - [Plugins](#plugins)
- [Setup Instructions](#setup-instructions)

---

## Quick Decision Guide

**I want automatic quality checks after every change**
→ Use **Hooks** (PostToolUse event) - [Example](./.claude/hooks/README.md)

**I want Claude to automatically apply patterns**
→ Use **Skills** (model-invoked) - [Example](./.claude/skills/api-endpoint/SKILL.md)

**I want to trigger common workflows with a command**
→ Use **Slash Commands** (user-invoked) - [Example](./.claude/commands/review.md)

**I want isolated research without polluting context**
→ Use **Subagents** (separate context) - [Example](./.claude/agents/code-reviewer.md)

**I want to package everything for my team**
→ Use **Plugins** (bundling) - [Example](./sample-plugin/)

---

## Repository Structure

```
advanced-claude-code/
├── README.md                          # This file (presentation + guide)
├── SETUP.md                           # Detailed setup instructions
│
├── .claude/                           # Project-level Claude Code config
│   ├── commands/                      # Slash commands
│   │   ├── review.md                  # Code review workflow
│   │   ├── test.md                    # Test generation
│   │   └── deploy.md                  # Deployment workflow
│   │
│   ├── agents/                        # Subagent definitions
│   │   ├── code-reviewer.md           # Security & quality reviewer
│   │   ├── test-writer.md             # Test generation specialist
│   │   └── doc-writer.md              # Documentation specialist
│   │
│   ├── skills/                        # Agent skills
│   │   ├── api-endpoint/              # API creation skill
│   │   │   ├── SKILL.md
│   │   │   └── resources/
│   │   │       └── examples.md
│   │   └── error-handling/            # Error handling patterns
│   │       └── SKILL.md
│   │
│   └── hooks/                         # Event handlers & scripts
│       ├── README.md                  # Hook documentation
│       └── format-on-save.sh          # Auto-formatting script
│
├── sample-app/                        # Working example application
│   ├── api/                           # Task management API
│   │   ├── tasks.py                   # Example endpoint
│   │   └── users.py                   # Example endpoint
│   ├── tests/                         # Test examples
│   └── README.md                      # App documentation
│
└── sample-plugin/                     # Complete plugin example
    ├── .claude-plugin/
    │   └── plugin.json                # Plugin metadata
    ├── commands/                      # Bundled commands
    ├── agents/                        # Bundled agents
    └── skills/                        # Bundled skills
```

---

## Practical Examples

### Example 1: Auto-Format on Save (Hook)

**Location:** `.claude/hooks/format-on-save.sh`

Automatically formats code with Prettier after every file edit:

```bash
#!/bin/bash
# Reads tool input as JSON, extracts file path, runs prettier
file_path=$(jq -r '.tool_input.file_path')
if [[ "$file_path" =~ \.(ts|js|tsx|jsx)$ ]]; then
    npx prettier --write "$file_path" 2>/dev/null
fi
```

**Configuration in `~/.claude/settings.json`:**
```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Edit|Write",
      "hooks": [{
        "type": "command",
        "command": ".claude/hooks/format-on-save.sh"
      }]
    }]
  }
}
```

### Example 2: API Endpoint Skill

**Location:** `.claude/skills/api-endpoint/SKILL.md`

Automatically triggers when you ask Claude to create API endpoints. Uses progressive disclosure - only loads full content when needed.

```markdown
---
name: api-endpoint
description: Create API endpoints with proper structure, validation, error handling, and tests
---

When creating an API endpoint:
1. Define request/response models
2. Implement validation
3. Add error handling
4. Generate tests
5. Update router

See resources/examples.md for complete patterns.
```

### Example 3: Code Review Command

**Location:** `.claude/commands/review.md`

Run `/review` to trigger comprehensive code review:

```markdown
---
description: Comprehensive code review checklist
---

Review recent changes for:
1. Security vulnerabilities
2. Performance issues
3. Best practices compliance
4. Test coverage gaps

Provide specific, actionable feedback with code examples.
```

### Example 4: Code Reviewer Subagent

**Location:** `.claude/agents/code-reviewer.md`

Specialized reviewer with isolated context:

```markdown
---
name: code-reviewer
description: Expert code review specialist for security, quality, and maintainability reviews
tools: Read, Grep, Glob, Bash
---

You are a senior code reviewer. Focus on:
- Security vulnerabilities (injection, auth, data exposure)
- Performance bottlenecks
- Code maintainability
- Test coverage

Provide specific examples and suggested fixes.
```

---

## Full Presentation

### Who am I?

**Alex Meckes**
TPM → GenAI, Learning & Community

---

### What I'll be going over

- Subagents
- Hooks
- Slash Commands
- Skills & Plugins

---

### A Primer

**Important Context:**

- These are very new features, best practices not fully understood yet
- Mostly geared towards optimization & context management
- Not needed to get started - basics work great!
- Most of this is prompt engineering, not new technology
- **Plan → Do → Review** will get you 80% of the value

---

## Subagents

### What are they?

- Specialized AI assistants with custom system prompts
- Independent context windows that run in parallel
- Task-specific configurations with their own tool permissions
- Pre-configured AI personalities Claude can delegate work to

### What are they useful for?

- **Getting and preparing context** (research, file gathering)
- **Working with MCP servers** (focused tool usage)
- **Parallel problem-solving** (multiple approaches simultaneously)
- **Exploratory tasks** that might pollute main context
- **Domain-specific expertise** (code review, testing, docs)

### When NOT to use them?

- **Multiple coding tasks that need coordination** - Rolling up separate implementations is hard
- **When you need tight coordination** between tasks
- **When context switching overhead** exceeds benefits
- **Simple tasks** that don't require specialized expertise

### How do I invoke them?

**Three ways:**

1. **Natural language (just ask!):**
   ```
   "Use the code-reviewer subagent to check my changes"
   "Have the test-writer subagent fix these failing tests"
   ```

2. **Automatic invocation by Claude:**
   - Claude auto-selects based on task description
   - Matches against subagent's `description` field
   - No manual invocation needed!

3. **Via `/agents` command** (for management):
   ```bash
   /agents  # Opens management interface
   ```

### Creating a subagent

1. Run `/agents` command
2. Select "Create New Agent"
3. Choose scope (project or user)
4. Option 1: "Generate with Claude" (recommended)
5. Option 2: Manual definition

**Configuration structure:**

```markdown
---
name: code-reviewer
description: Expert code review specialist. Use for quality, security, and maintainability reviews.
tools: Read, Grep, Glob, Bash
model: inherit
---

You are a senior code reviewer ensuring high standards...
[detailed system prompt with instructions]
```

**Storage locations:**
- User-level: `~/.claude/agents/`
- Project-level: `.claude/agents/`

### Practical Examples

**See working examples in `.claude/agents/`:**
- `code-reviewer.md` - Security & quality review
- `test-writer.md` - Comprehensive test generation
- `doc-writer.md` - Technical documentation

---

## Hooks

### What are they?

Shell commands that execute at specific points in Claude Code's lifecycle. Provides **deterministic control** - actions always happen.

**Hook Events:**

- **UserPromptSubmit** — Before Claude processes user input
- **PreToolUse** — Before tool execution (can block)
- **PostToolUse** — After successful tool completion
- **Stop** — When Claude finishes responding
- **SubagentStop** — When subagent completes
- **PreCompact** — Before context compaction
- **SessionStart** — New session or resume
- **Notification** — When notifications sent

### What are they useful for?

- **Auto-format code** (Prettier, ESLint)
- **Run linters/tests** automatically
- **Block dangerous commands** (rm -rf prevention)
- **Transform commands** (bun → npm)
- **Observability** (log all tool usage)
- **Git operations** (auto-commit patterns)

### When NOT to use them?

- When they add significant latency
- For operations that should be explicit/manual
- When they create confusing side effects
- Over-automation that loses control
- When debugging becomes harder

### How do I implement them?

**Use `/hooks` command for interactive setup:**

```bash
/hooks  # Guided setup
```

**Configuration: `~/.claude/settings.json`**

```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "Bash",
      "hooks": [{
        "type": "command",
        "command": "your-script.sh"
      }]
    }]
  }
}
```

**Hook input/output:**
- Receives JSON via stdin
- Process and modify data
- Exit codes:
  - `0`: Continue normally
  - `2`: Block action (PreToolUse only)
  - Other: Show error

**Available environment variables:**
- `$CLAUDE_TOOL_NAME` - Tool being used
- `$CLAUDE_FILE_PATH` - File path for file operations
- `$CLAUDE_PROJECT_DIR` - Project directory

### Practical Examples

**1. Auto-format on save:**
```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Edit|Write",
      "hooks": [{
        "type": "command",
        "command": ".claude/hooks/format-on-save.sh"
      }]
    }]
  }
}
```

**2. Block dangerous commands:**
```bash
#!/bin/bash
# Block rm -rf / and similar dangerous patterns
if echo "$TOOL_INPUT" | jq -r '.tool_input.command' | grep -qE 'rm -rf /|DROP DATABASE'; then
    exit 2  # Block the command
fi
exit 0
```

**3. Run tests after changes:**
```json
{
  "hooks": {
    "Stop": [{
      "matcher": "",
      "hooks": [{
        "type": "command",
        "command": "npm test"
      }]
    }]
  }
}
```

**See working examples in `.claude/hooks/`**

---

## Slash Commands

### What are they?

Custom prompts stored as Markdown files, triggered with `/command-name`. Reusable templates for common workflows.

**Key benefits:**
- Reduce token consumption
- Standardize processes across team
- Speed up repetitive tasks
- Version control friendly

### Types of slash commands

**Built-in:**
- `/help`, `/agents`, `/compact`, `/clear`
- `/permissions`, `/plugin`, `/hooks`, `/mcp`

**Custom (two scopes):**

1. **Project commands** (`.claude/commands/`)
   - Shared via git
   - Team workflows
   - Shows "(project)" in `/help`

2. **Personal commands** (`~/.claude/commands/`)
   - Your personal workflows
   - Available everywhere
   - Shows "(user)" in `/help`

### How do I create them?

**Basic structure:**

```bash
# Create command
cat > .claude/commands/review.md << 'EOF'
Review this code for:
1. Security vulnerabilities
2. Performance issues
3. Best practices
4. Test coverage

Provide specific, actionable feedback.
EOF
```

**With frontmatter (recommended):**

```markdown
---
description: Comprehensive code review
argument-hint: [file-or-directory]
---

Review the specified code for:
1. Security vulnerabilities
2. Performance bottlenecks
3. Best practices
4. Test coverage

Focus on: $ARGUMENTS
```

**Using arguments:**
- `$ARGUMENTS` - All arguments as single string
- `$1`, `$2`, etc. - Individual positional arguments

### Practical Examples

**See working examples in `.claude/commands/`:**
- `review.md` - Code review workflow
- `test.md` - Test generation
- `deploy.md` - Deployment checklist

### Namespacing

Organize with directories:

```bash
.claude/commands/
├── dev/review.md
├── dev/test.md
└── deploy/staging.md
```

Use with: `/dev:review` or `/deploy:staging`

### Model-invoked commands

Claude can automatically execute slash commands when you reference them in CLAUDE.md or instructions!

**Requirement:** Command must have `description` in frontmatter.

---

## Skills

### What are they?

Directories containing `SKILL.md` with instructions, scripts, and resources. Claude loads them dynamically when relevant. Uses **progressive disclosure** for token efficiency.

**Key characteristics:**
- **Model-invoked**: Claude decides when to use (unlike slash commands)
- **Context efficient**: Only name + description loaded initially (~30-50 tokens)
- **Progressive disclosure**: Full content loads only when needed
- **Composable**: Multiple skills work together automatically
- **Portable**: Work across Claude.ai, API, and Claude Code

### What are they useful for?

- **Domain-specific workflows** (React patterns, Python conventions)
- **Automatic best practices** (auto-detecting project type)
- **Reusable expertise** (package common patterns)
- **Team knowledge sharing** (distribute as files)
- **Reducing repetitive prompting** (encode knowledge once)

### When NOT to use them?

- One-off tasks
- When flexibility > consistency
- Over-engineering simple workflows
- When debugging becomes harder
- Unique project requirements

### How do I implement them?

**Directory structure:**

```
~/.claude/skills/              # Personal (all projects)
  my-skill/
    SKILL.md                   # Required
    resources/                 # Optional
      examples.md
    scripts/                   # Optional
      helper.py

.claude/skills/                # Project (team-shared)
  team-skill/
    SKILL.md
```

**SKILL.md format:**

```markdown
---
name: my-skill-name
description: Brief description of what this does and when to use it
---

# Skill Name

## Instructions
Clear, step-by-step guidance for Claude.

## Examples
Concrete examples showing usage.
```

### Progressive disclosure in action

**Level 1: Discovery** (always loaded)
- Name and description from frontmatter
- ~30-50 tokens per skill
- Claude decides if relevant

**Level 2: Main instructions** (loaded when invoked)
- Full SKILL.md content
- Core instructions and examples

**Level 3: Additional resources** (loaded on demand)
- Separate referenced files
- `resources/examples.md`, etc.
- Only loaded if needed

### Practical Examples

**See working examples in `.claude/skills/`:**
- `api-endpoint/` - Create API endpoints with best practices
- `error-handling/` - Proper error handling patterns

**Example: API Endpoint Skill**

```markdown
---
name: api-endpoint
description: Create API endpoints with proper structure, validation, and tests
---

# API Endpoint Skill

## When to Use
Auto-triggers when creating REST API endpoints.

## Structure
1. Define request/response models
2. Implement validation
3. Add error handling
4. Generate tests
5. Update router

## Resources
See `resources/examples.md` for complete patterns.
```

### Skills with executable code

Skills can include scripts Claude can execute:

```markdown
---
name: pdf-processor
description: Extract text and tables from PDF files
---

# PDF Processor Skill

## Usage
When user mentions PDFs:

1. Use `scripts/extract_pdf.py`
2. Parse extracted data
3. Return structured results

## Script
```python
python scripts/extract_pdf.py input.pdf
```
```

### Best practices

1. **Description is critical** - Claude uses it for invocation decision
2. **Keep SKILL.md scannable** - Clear headers
3. **Reference additional files** - Don't bloat main file
4. **Include examples** - Show concrete usage
5. **Version your skills** - Track changes
6. **Test incrementally** - Start simple
7. **Skills compose automatically** - Claude uses multiple

---

## Plugins

### What are they?

Lightweight packages bundling any combination of:
- Slash commands
- Subagents
- Skills
- MCP servers
- Hooks

Distributed through marketplaces, toggleable on/off.

### What are they useful for?

- **Enforcing standards** (team consistency)
- **Supporting users** (OSS maintainer tooling)
- **Sharing workflows** (debugging, deployment)
- **Connecting tools** (MCP servers with config)
- **Team distribution** (complete setups)

### When NOT to use them?

- Built-in features suffice
- Single file easier to share
- Still experimental/changing
- Need frequent modifications
- Personal-only workflows

### How do I implement them?

**Structure:**

```
my-plugin/
├── .claude-plugin/
│   └── plugin.json           # Metadata
├── commands/                 # Slash commands
├── agents/                   # Subagents
├── skills/                   # Skills
├── hooks/                    # Hooks
│   └── hooks.json
├── .mcp.json                 # MCP servers
└── scripts/                  # Hook scripts
```

**plugin.json:**

```json
{
  "name": "my-plugin",
  "version": "1.0.0",
  "description": "What this plugin does",
  "author": "Your Name",
  "repository": "https://github.com/user/repo"
}
```

### Using plugins

**Install from marketplace:**
```bash
/plugin marketplace add anthropics/skills
/plugin  # Browse and install
/plugin install plugin-name
```

**Install from local:**
```bash
/plugin add /path/to/plugin
```

**Management:**
```bash
/plugin              # Interactive
/plugin list         # Show installed
/plugin disable name # Disable
/plugin enable name  # Enable
/plugin remove name  # Uninstall
```

### Creating a marketplace

**Repository with `.claude-plugin/marketplace.json`:**

```json
{
  "name": "My Marketplace",
  "description": "Collection of plugins",
  "plugins": [{
    "name": "my-plugin",
    "description": "What it does",
    "path": "plugins/my-plugin"
  }]
}
```

### Practical Example

**See working example in `sample-plugin/`** - Complete plugin bundling commands, agents, and skills for task management workflows.

---

## Putting It All Together

### Real-World Workflow

**Scenario: Building a new API endpoint with full automation**

1. **Start with Skills** (automatic structure)
   ```
   You: "Create a user preferences API endpoint"

   → api-endpoint skill auto-triggers
   → Creates file structure
   → Generates test template
   ```

2. **Hooks ensure quality** (automatic checks)
   ```
   → PostToolUse hook runs after edits:
      - Prettier formats code
      - ESLint fixes issues

   → Stop hook runs when complete:
      - Test suite executes
      - Coverage reported
   ```

3. **Subagent reviews** (isolated context)
   ```
   → Claude invokes code-reviewer subagent
   → Separate context for focused review
   → Security, performance, best practices
   → Returns specific feedback
   ```

4. **Slash command deploys** (manual trigger)
   ```
   You: /deploy-staging

   → Pre-defined deployment workflow
   → Runs checks
   → Deploys if passing
   ```

### Complete Example Flow

```
User: "Create a user preferences API with Redis caching"

    ↓

[Skill: api-endpoint] Auto-triggers
├── Detects API creation from description
├── Creates /api/preferences endpoint
├── Sets up proper structure
└── Generates test file

    ↓

[Main Claude] Implements feature
├── Writes endpoint code
├── Adds Redis caching
└── Implements validation

    ↓

[Hook: PostToolUse] Runs after each edit
├── Prettier formats code
├── ESLint fixes issues
└── TypeScript validates

    ↓

[Subagent: code-reviewer] Claude invokes
├── Isolated context for review
├── Checks security issues
├── Validates caching implementation
└── Returns recommendations

    ↓

[Main Claude] Applies feedback
├── Implements suggestions
└── Adds error handling

    ↓

[Hook: Stop] Runs when complete
├── Full test suite runs
├── Coverage report generated
└── Results logged

    ↓

User: /deploy-staging

    ↓

[Slash Command] Deploys
├── Pre-deployment checks
├── Runs staging deployment
└── Verifies success
```

---

## Feature Comparison & Composition

### Understanding Overlap

|Feature           |Invocation           |Context    |Best For                                |Token Cost                      |
|------------------|---------------------|-----------|----------------------------------------|--------------------------------|
|**Subagents**     |Auto/Manual          |Isolated   |Complex tasks, research, parallelization|High (separate context)         |
|**Hooks**         |Automatic (events)   |Shared     |Deterministic actions, validation       |Low (no context)                |
|**Skills**        |Auto (model-invoked) |Progressive|Domain expertise, reusable patterns     |Low (30-50 tokens until invoked)|
|**Slash Commands**|Manual (user-invoked)|Shared     |Frequent workflows, templates           |Medium (full prompt)            |
|**Plugins**       |N/A (container)      |N/A        |Bundling & distribution                 |Varies (sum of contents)        |

### When to use what

**Use Subagents when:**
- Need isolated context for exploration
- Running parallel specialized tasks
- Want domain expert with custom tools
- Research might pollute main context

**Use Hooks when:**
- Need guaranteed execution (deterministic)
- Lifecycle events (before/after tools)
- Integration with external tools
- Quality gates and validation

**Use Skills when:**
- Encoding domain expertise
- Want automatic Claude invocation
- Need progressive disclosure efficiency
- Building reusable team patterns

**Use Slash Commands when:**
- Frequent manual workflows
- Need argument passing
- User-initiated templates
- Reducing repetitive typing

**Use Plugins when:**
- Bundling multiple features
- Distributing to team/community
- Want easy enable/disable
- Sharing complete workflows

### Recommended combinations

**Simple Project:**
```
Skills (automatic patterns) + Slash Commands (manual workflows)
```

**Medium Project:**
```
Skills + Hooks (quality gates) + Slash Commands
```

**Complex Project:**
```
Everything: Skills + Hooks + Subagents + Slash Commands
Distributed via: Plugins
```

### Key Principles

1. **Start simple** - Add complexity only when needed
2. **Skills can't nest** - Keep flat and composable
3. **Bundle for reuse** - Package working combinations
4. **Document setup** - Team needs to understand
5. **Iterate** - Adjust based on actual usage
6. **Progressive disclosure** - Load only what's needed

---

## Setup Instructions

### Getting Started

1. **Clone this repository:**
   ```bash
   git clone https://github.com/yourusername/advanced-claude-code
   cd advanced-claude-code
   ```

2. **Explore the examples:**
   ```bash
   # Try the sample app
   cd sample-app
   python api/tasks.py

   # Check out slash commands
   cat .claude/commands/review.md

   # Look at skills
   cat .claude/skills/api-endpoint/SKILL.md
   ```

3. **Install hooks (optional):**
   ```bash
   # Copy sample hooks configuration to your settings
   # See SETUP.md for detailed instructions
   ```

4. **Try the features:**
   ```
   # In Claude Code:
   /review                    # Run code review command
   "Create a new endpoint"    # Triggers api-endpoint skill
   "Use code-reviewer agent"  # Invoke subagent
   ```

### Detailed Setup

See [SETUP.md](./SETUP.md) for:
- Complete installation instructions
- Hook configuration
- Subagent setup
- Plugin installation
- Troubleshooting

---

## Key Takeaways

1. **Context management is key** - These features optimize what Claude sees and when
2. **Progressive disclosure wins** - Skills load only what's needed (30-50 tokens initially)
3. **Automation over repetition** - Hooks ensure actions happen deterministically
4. **Compose, don't duplicate** - Features work together automatically
5. **Share team knowledge** - Skills and plugins make expertise transferable
6. **Experiment intelligently** - Best practices still emerging, start simple

**Remember:** Plan → Do → Review gets you 80% of the value. These advanced features optimize the remaining 20%.

---

## Resources

- [Claude Code Documentation](https://docs.claude.com/en/docs/claude-code)
- [Anthropic Skills Repository](https://github.com/anthropics/skills)
- [Skills Engineering Blog](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- Community marketplaces and plugin repositories

---

## Questions?

**Discussion topics:**
- What workflows would you automate?
- Which features would help your team most?
- What challenges do you see in adoption?

**Contributing:**
- Found an issue? Open a GitHub issue
- Have improvements? Submit a PR
- Want to share your examples? We'd love to see them!

---

## License

MIT License - Feel free to use and modify these examples for your projects.

## Author

**Alex Meckes**
TPM → GenAI, Learning & Community
