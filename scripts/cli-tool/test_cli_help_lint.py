import io, json, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
import cli_help_lint as lint

HELP = """Usage: cardano-cli {era} thing make (--yes | --no) --cc-hot-hash HASH
                                     [--out-file FILEPATH]{usage}

  Make a thing{stop}

Available options:
  --cc-hot-hash HASH       Cold script hash.
  --out-file FILEPATH      The output
                           file.
  --a-flag-that-is-longer-than-the-column TEXT
                           Long flag.
{extra}  -h,--help                Show this help text
"""


class LintTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.write("conway", stop=".")
        self.write("dijkstra", usage="\n   --new-flag INT", extra="  --new-flag INT           New.\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, era, usage="", extra="", stop=""):
        text = HELP.format(era=era, usage=usage, extra=extra, stop=stop)
        (self.dir / f"{era}_thing_make.cli").write_text(text)

    def found(self, check):
        commands, _ = lint.load(self.dir)
        return [(f.subject, f.detail) for f in lint.run_checks(commands, ["conway", "dijkstra"]) if f.check == check]

    def test_parses_wrapped_and_long_options(self):
        command = lint.parse_file(self.dir / "conway_thing_make.cli")
        options = {o.flags[-1]: (o.metavar, o.description) for o in command.options}
        self.assertEqual(options["--out-file"], ("FILEPATH", "The output file."))
        self.assertEqual(options["--a-flag-that-is-longer-than-the-column"], ("TEXT", "Long flag."))
        self.assertEqual(options["--help"], ("", "Show this help text"))
        self.assertEqual(command.description, "Make a thing.")

    def test_flags_without_help_text(self):
        self.assertIn(("conway thing make", "--yes"), self.found("undocumented-option"))
        self.assertEqual(len(self.found("undocumented-option")), 4)

    def test_role_mismatch(self):
        self.assertEqual(self.found("role-mismatch"), [("--cc-hot-hash", 'says cold: "Cold script hash." (x2)')])

    def test_era_difference(self):
        self.assertEqual(self.found("era-option-diff"),
                         [("thing make", "--new-flag only in dijkstra (conway / dijkstra)")])

    def test_command_style(self):
        self.assertEqual([s for s, _ in self.found("command-description-style")], ["dijkstra thing make"])

    def test_baseline_and_exit_status(self):
        baseline = self.dir / "baseline.json"
        run = lambda *a: lint.main([str(self.dir), *a])
        with redirect_stdout(io.StringIO()):
            self.assertEqual(run(), 0)
            self.assertEqual(run("--fail-on", "role-mismatch"), 1)
            self.assertEqual(run("--write-baseline", str(baseline)), 0)
            self.assertEqual(run("--baseline", str(baseline), "--fail-on", "role-mismatch"), 0)
        self.assertTrue(json.loads(baseline.read_text()))


if __name__ == "__main__":
    unittest.main()