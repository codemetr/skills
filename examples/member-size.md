# Member-size adoption

Use the target repository's existing tool and read its versioned documentation.
Tool **0.2.0** introduced `codeLines`, `statementCount`, `memberHotspots`,
`maxMemberCodeLines` and `maxMemberStatements`. The plugin checks which fields
the installed version provides. Keep the project's current pin unless an
upgrade is approved.

With the verified tool 0.5.0, analyze the intended source using
`codemetr-csharp analyze src --format json --top 10` (prefix with `dotnet tool run`
for a local installation). Inspect memberHotspots with exact source/overload identity.
Code lines and syntactic statements distinguish a long flat method from a short
branch-heavy one. They do not prove that a method has a single responsibility.

After explicit policy approval, a tool 0.2.0 or later configuration can include:

```json
{ "rules": { "maxMemberCodeLines": 40, "maxMemberStatements": 25 } }
```

These values are illustrative choices, not defaults or universal recommendations.
Equality passes. Preserve existing rules, overrides and baseline ratchets. Explain
unsupported fields before making changes with an older version. Reformatting to
hide lines is not an appropriate fix.

Use the static hotspot list for method size and a separate Cover report for
test coverage. Check that both reports refer to the same source revision before
combining their results.
