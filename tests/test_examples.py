import os
from pathlib import Path
import re
import subprocess
import tempfile
import textwrap
import unittest

from test_packaging import ROOT, load


class ConsumerExamplesTests(unittest.TestCase):
    def test_documented_install_commands_match_the_example_manifest(self):
        manifest = load("examples/dotnet-tools.json")["tools"]
        for path in ("examples/README.md", "INSTALL.md", *(
            p.relative_to(ROOT) for p in ROOT.glob("plugins/*/references/tool.md")
        )):
            text = (ROOT / path).read_text(encoding="utf-8")
            pins = re.findall(r"dotnet tool install (?:--global )?(Codemetr\.CSharp(?:\.Cover)?\.Tool) --version ([0-9.]+)", text)
            self.assertTrue(pins, path)
            for package, version in pins:
                self.assertEqual(version, manifest[package.lower()]["version"], path)

    def test_coverage_workflow_uses_event_bases_and_separate_report_destination(self):
        workflow = (ROOT / "examples/codemetr-cover-guard.yml").read_text(encoding="utf-8")
        self.assertIn("github.event.pull_request.base.sha || github.event.merge_group.base_sha || github.event.before", workflow)
        self.assertIn("path: ${{ runner.temp }}/codemetr-cover-report.json", workflow)
        script = workflow.split("        run: |\n", 1)[1].split("      - uses: actions/upload-artifact", 1)[0]
        script = textwrap.dedent(script)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            policy = root / "codemetr-cover.json"
            policy.write_text('{"rules":{"diffLineCoverage":80}}', encoding="utf-8")
            dotnet = root / "dotnet"
            dotnet.write_text('#!/bin/bash\nprintf "%s\\n" "$@"\n', encoding="utf-8")
            dotnet.chmod(0o755)
            for base, expected in (("a" * 40, ["--base", "a" * 40]), ("0" * 40, []), ("", [])):
                with self.subTest(base=base):
                    result = subprocess.run(
                        ["bash", "-eu", "-c", script],
                        cwd=root,
                        env={**os.environ, "PATH": f"{root}{os.pathsep}{os.environ['PATH']}",
                             "BASE_SHA": base, "RUNNER_TEMP": str(root / "runner")},
                        text=True,
                        capture_output=True,
                        check=True,
                    )
                    self.assertEqual(result.stdout.splitlines(), [
                        "tool", "run", "codemetr-csharp-cover", "--", "check", *expected,
                        "--format", "github", "--output", str(root / "runner/codemetr-cover-report.json"),
                    ])
                    self.assertEqual(policy.read_text(encoding="utf-8"), '{"rules":{"diffLineCoverage":80}}')
