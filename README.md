# Codemetr Skills

Portable C# code-quality and test-coverage skills for **Claude Code**, **GitHub Copilot CLI** and **Codex CLI**,
powered by the Codemetr .NET tools [`codemetr-csharp`](https://github.com/codemetr/Codemetr.CSharp) and
[`codemetr-csharp-cover`](https://github.com/codemetr/Codemetr.CSharp.Cover).

| Plugin | Skills |
| --- | --- |
| `codemetr-csharp` | `analyze`: explain measured hotspots and review SOLID evidence; `guard`: validate changes without weakening quality rules |
| `codemetr-csharp-cover` | `coverage`: coverage per member, risky untested code, worklists below a threshold; `coverage-guard`: diff coverage and closing gaps with meaningful tests |

You do not need to name Codemetr or invoke a slash command. Once installed and
enabled, the skills can be selected by the agent for natural-language requests:

- "Zeige mir die Code-Metriken dieses C#-Projekts."
- "Welche Methoden sind lang, obwohl sie kaum Verzweigungen haben?"
- "Welche Klassen haben eine hohe Komplexität oder Kopplung?"
- "Prüfe meine C#-Änderungen auf Codequalität und Grenzwertverletzungen."
- "Prüfe die SOLID-Hinweise für diese C#-Klasse am Code. Welche sind begründet?"
- "Check whether this refactoring worsens our C# complexity metrics."
- "Wie hoch ist die Testabdeckung und welche Methoden sind ungetestet?"
- "Zeige alle Stellen unter 80 Prozent Abdeckung."
- "Prüfe, ob meine C#-Änderungen durch Tests abgedeckt sind."

Selection depends on the client and model; these are routing cues, not mandatory
keyword hooks. Explicit skill invocation remains available when needed.

## Quick start

Requires the .NET 10 SDK and the separately installed `Codemetr.CSharp.Tool`.
New installations target tool **0.5.0**. Plugin **0.3.6** has an independent
version. Existing projects keep their pinned tool unless an upgrade is approved.
If prerequisites are missing, the skills offer to install or restore them, wait
for confirmation, then verify setup and continue the requested task.
Marketplace commands work once these files are published on the default branch.
See the **[installation guide](INSTALL.md)** for tool setup, existing projects,
updates, local development and troubleshooting.

### Claude Code

```text
/plugin marketplace add codemetr/skills
/plugin install codemetr-csharp@codemetr-skills
/plugin install codemetr-csharp-cover@codemetr-skills
```

Start a new session (or reload plugins), then invoke:

```text
/codemetr-csharp:analyze
/codemetr-csharp:guard
/codemetr-csharp-cover:coverage
/codemetr-csharp-cover:coverage-guard
```

The coverage setup uses `Codemetr.CSharp.Cover.Tool` **0.1.4** and requires a Coverlet package in each test project
(`coverlet.collector` on VSTest, `coverlet.MTP` on Microsoft.Testing.Platform); see the
[coverage setup](INSTALL.md#coverage-plugin).

### GitHub Copilot CLI

In your terminal, using a current Copilot CLI with plugin support:

```bash
copilot plugin marketplace add codemetr/skills
copilot plugin install codemetr-csharp@codemetr-skills
copilot plugin install codemetr-csharp-cover@codemetr-skills
```

Start a new Copilot session in your C# repository and ask, for example:
"Zeige mir die Code-Metriken dieses C#-Projekts."
Inside an interactive session, the equivalent commands start with
`/plugin marketplace add` and `/plugin install`.

### Codex CLI

Use a current Codex CLI with plugin marketplace support:

```bash
codex plugin marketplace add codemetr/skills
```

Open `/plugins`, select **Codemetr Skills**, and install `codemetr-csharp` and/or `codemetr-csharp-cover`.
Start a new session and ask to analyze C# code or run the Codemetr guard. The
plugin browser and installation UI depend on the host and CLI version.

Both marketplace manifests reference the same plugin and `SKILL.md` files.
Claude Code and Copilot CLI use `.claude-plugin/marketplace.json`; Codex uses
`.agents/plugins/marketplace.json` and a `.codex-plugin/plugin.json` compatibility
manifest. Copilot CLI compatibility follows GitHub's documented manifest support;
installation and skill activation have not yet been runtime-tested in Copilot.
Other clients may support the portable skills, but are not yet tested.

## SOLID review

The analyze skill checks a concrete design concern against C# source, callers,
contracts and tests. Tool 0.5.0 can produce SOLID observations. The skill also
reviews C# sources directly when an older tool version is pinned.
For a SOLID design review, an independent architecture subagent checks a frozen
snapshot and returns a handover tied to that snapshot. Edits to the reviewed
candidate require a fresh review.
[Case-by-case review guide](plugins/codemetr-csharp/references/solid-review.md)

## A skill is not mandatory enforcement

Skills guide an agent; they do not automatically run after every edit and do not
install hooks. Keep a full check in required CI to enforce quality before merges.
See [the example workflow](examples/codemetr-guard.yml) and
[tool-manifest setup](examples/README.md). It assumes the target
repository has committed a tool manifest containing Codemetr and an appropriate
`global.json`. This marketplace's own CI validates its packaging and smoke-tests
the published tool; it does not enforce a consuming project's quality gate.

## Contributing and validation

```bash
python -m unittest discover -s tests -v
```

CI checks marketplace consistency, plugin versions, skill metadata, references
and basic sensitive-file/token patterns. These checks are not a full secret
scanner or a substitute for review. Behavioral scenarios are in
`evals/evals.json`; they have not yet been benchmarked against live agents.

Never commit credentials, personal account details, machine-specific paths,
private reports or private source fixtures. See [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE).


## Code duplication

Tool 0.3.0 introduces opt-in C# duplication reports. Plugin 0.3.2 guides their
use and explains scoped counts, clone locations and the 50-token default.
Tool 0.4.0 and plugin 0.3.3 add reporting of duplicated code lines per selected
file and across the selection.
See the [tool reference](plugins/codemetr-csharp/references/tool.md#code-duplication).
The tool manifest still records the version for each project-local installation.

## Individual-method guidance

Since version 0.3.1, the plugin explains member-size measurements and static member hotspots from
published tool 0.2.0. Older tool 0.1.0 lacks these fields; existing repository pins
remain unchanged until an upgrade is approved. See
[member-size adoption](examples/member-size.md) for definitions and version checks.
Coverage joining remains separate from static metrics.
