# Consumer setup examples

The workflow in `codemetr-guard.yml` assumes a committed local tool manifest and
a compatible .NET 10 SDK selected by `global.json`. For a **new** repository
without a tool manifest, create one and install the published version:

```bash
dotnet new tool-manifest
dotnet tool install Codemetr.CSharp.Tool --version 0.5.0
dotnet tool restore
dotnet tool run codemetr-csharp -- --version
dotnet tool run codemetr-csharp -- check src --format text
```

`dotnet-tools.json` shows a manifest with both Codemetr tools. Commit the generated
`.config/dotnet-tools.json`; do not overwrite an existing project's manifest or
change its pin without approval. Then copy the example workflow into that
project's `.github/workflows/` directory and require its guard check before merge.
This marketplace repository is not the target C# repository.

Run the measurements with the local tool.

```bash
dotnet tool run codemetr-csharp -- analyze src --format json
dotnet tool run codemetr-csharp -- check src --include-metrics --format json
```

For an existing real Stryker report, optionally add
`--mutation-report reports/mutation.json` to `analyze`. Importing is not test
execution and the report's source correspondence must be checked separately.

See the [runnable sample and expected interpretation](https://github.com/codemetr/Codemetr.CSharp/tree/main/examples)
for partial types, dependency cycles, cognitive complexity, cohesion and a clearly
synthetic mutation-import example. These advisory measurements do not create
new default thresholds. Keep the project's policy when upgrading a tool or plugin.

## Coverage guard workflow

Install Cover in the consumer repository and use the coverage engine that
`doctor` identifies for each test project.

```bash
dotnet tool install Codemetr.CSharp.Cover.Tool --version 0.1.4
dotnet tool run codemetr-csharp-cover -- doctor --format text
```

Copy [the coverage workflow](codemetr-cover-guard.yml) to the consumer's
`.github/workflows/` directory. It compares a pull request against its base
commit, a merge group against the queue base, and a push against the previous
branch tip. A newly created ref with an all-zero previous SHA uses the
tool's configured base or normal default.

The workflow writes `codemetr-cover-report.json` in the runner's temporary
directory and attaches it as an artifact. Keep `codemetr-cover.json` in the
project root for coverage policy. Use the [runnable Cover sample](https://github.com/codemetr/Codemetr.CSharp.Cover/tree/main/tests/fixtures/Sample)
to see which evidence a worklist and the guard produce.
