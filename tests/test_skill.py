"""Checks for the skill script. Run after `python tools/lg.py build`:

  python -m unittest discover tests
"""
import contextlib
import io
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True  # keep __pycache__ out of the skill folder that gets zipped
sys.path.insert(0, str(ROOT / "skill" / "lawful-good" / "scripts"))
import lawful_good as lg  # noqa: E402

BUNDLE = json.loads((ROOT / "dist" / "lawful-good.json").read_text("utf-8"))
TREE = next(t for t in BUNDLE["decision_trees"] if t["id"] == "decaid.eu-ai-act-triage")
FRAMEWORK = BUNDLE["frameworks"][0]
CATALOG = BUNDLE["assessment_catalogs"][0]
CRITICAL = {n["id"] for n in TREE["nodes"] if n.get("critical")}


def all_paths(given=()):
    """Every complete path through the tree, found by asking the walker itself."""
    step = lg.triage(TREE, list(given), "de")
    if step["status"] == "outcome":
        yield given, step
        return
    for answer in step["answers"]:
        yield from all_paths((*given, (step["node"], answer["id"])))


class Triage(unittest.TestCase):
    def test_starts_with_the_start_node(self):
        self.assertEqual(lg.triage(TREE, [], "de")["node"], TREE["start"])

    def test_every_path_ends_and_unclear_on_critical_stops(self):
        paths = list(all_paths())
        self.assertTrue(any(step["outcome"]["type"] == "continue" for _, step in paths))
        for given, step in paths:
            record = step["record"]
            self.assertEqual(record["approved-by"], "", "a person approves, never the script")
            self.assertEqual(len(record["answers"]), len(given))
            if any(node in CRITICAL and answer == "unclear" for node, answer in given):
                self.assertEqual(step["outcome"]["type"], "stop", given)

    def test_questions_cannot_be_skipped_or_invented(self):
        later = next(n["id"] for n in TREE["nodes"] if n["id"] != TREE["start"])
        for bad in ([(later, "yes")], [(TREE["start"], "maybe")],
                    [(TREE["start"], "unclear"), (later, "yes")]):
            with self.assertRaises(lg.UsageError):
                lg.triage(TREE, bad, "de")

    def test_unverified_tree_is_flagged(self):
        _, step = next(all_paths())
        self.assertEqual(bool(step["notices"]), TREE["verification"]["status"] == "unverified")


LABELLING = next(t for t in BUNDLE["decision_trees"] if t["id"] == "decaid.eu-ai-act-labelling")


def label_paths(given=()):
    step = lg.triage(LABELLING, list(given), "de")
    if step["status"] == "outcome":
        yield given, step
        return
    for answer in step["answers"]:
        yield from label_paths((*given, (step["node"], answer["id"])))


class Labelling(unittest.TestCase):
    def test_every_path_ends_with_a_clear_type(self):
        critical = {n["id"] for n in LABELLING["nodes"] if n.get("critical")}
        types = set()
        for given, step in label_paths():
            types.add(step["outcome"]["type"])
            self.assertEqual(step["record"]["approved-by"], "")
            if any(node in critical and answer == "unclear" for node, answer in given):
                self.assertEqual(step["outcome"]["type"], "stop", given)
        self.assertEqual(types, {"obligation", "no-obligation", "stop"})

    def test_doubt_never_ends_in_the_all_clear(self):
        """'unclear' on a non-critical question keeps asking; it never leads straight to no-obligation."""
        for given, step in label_paths():
            node, answer = given[-1]
            if answer == "unclear":
                self.assertNotEqual(step["outcome"]["type"], "no-obligation", given)


TOOLS = next(t for t in BUNDLE["decision_trees"] if t["id"] == "decaid.ai-tool-approval")


def tool_paths(given=()):
    step = lg.triage(TOOLS, list(given), "de")
    if step["status"] == "outcome":
        yield given, step
        return
    for answer in step["answers"]:
        yield from tool_paths((*given, (step["node"], answer["id"])))


class ToolApproval(unittest.TestCase):
    def test_every_path_ends_and_critical_unclear_stops(self):
        critical = {n["id"] for n in TOOLS["nodes"] if n.get("critical")}
        types = set()
        for given, step in tool_paths():
            types.add(step["outcome"]["type"])
            self.assertEqual(step["record"]["approved-by"], "")
            if any(node in critical and answer == "unclear" for node, answer in given):
                self.assertEqual(step["outcome"]["type"], "stop", given)
        self.assertEqual(types, {"approved", "approved-with-conditions", "restricted", "rejected", "stop"})

    def test_doubt_never_leads_to_a_clean_approval(self):
        """Any 'unclear' answer either stops or leaves a flag behind; it never ends in a plain approval."""
        for given, step in tool_paths():
            if any(answer == "unclear" for _, answer in given):
                self.assertTrue(step["outcome"]["type"] == "stop" or step["flags"], given)

    def test_inventory_template_matches_record(self):
        import csv
        path = ROOT / "templates" / "ki-inventar-vorlage.csv"
        with open(path, encoding="utf-8-sig", newline="") as f:
            header = next(csv.reader(f, delimiter=";"))
        self.assertEqual(header, [field["label"]["de"] for field in TOOLS["record"]["fields"]])

    def test_no_training_optout_limits_to_public_data(self):
        flags = {f["id"]: f for f in TOOLS["flags"]}
        self.assertIn("public", flags["no-training-optout"]["text"]["en"].lower())


class Catalog(unittest.TestCase):
    def test_gates_cover_every_item_once(self):
        modules = [m["id"] for m in CATALOG.get("modules", [])]
        seen = [i["id"] for g in CATALOG["gates"]
                for i in lg.gate(CATALOG, BUNDLE["crosswalks"], g["id"], modules, "de")["items"]]
        self.assertEqual(sorted(seen), sorted(i["id"] for i in CATALOG["items"]))

    def test_module_items_need_the_module(self):
        plain = [i for g in CATALOG["gates"]
                 for i in lg.gate(CATALOG, BUNDLE["crosswalks"], g["id"], [], "de")["items"]]
        self.assertFalse(any(i.get("module") for i in plain))

    def test_one_language_only(self):
        text = json.dumps(lg.gate(CATALOG, BUNDLE["crosswalks"], CATALOG["gates"][0]["id"], [], "en"))
        self.assertNotIn('"de":', text)


class Framework(unittest.TestCase):
    def test_controls_follow_the_level(self):
        for level in FRAMEWORK["levels"]:
            got = lg.controls(FRAMEWORK, level["id"], "de")
            self.assertEqual([c["id"] for c in got["controls"]], level["mandatory_controls"])
            self.assertEqual(got["allowed"], level["allowed"])

    def test_unknown_level(self):
        with self.assertRaises(lg.UsageError):
            lg.controls(FRAMEWORK, "level-99", "de")


class CommandLine(unittest.TestCase):
    def run_main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            try:
                code = lg.main(list(argv))
            except SystemExit as stop:  # argparse rejects the argument
                code = stop.code
        return code, out.getvalue()

    def test_every_output_carries_the_disclaimer(self):
        gate, level = CATALOG["gates"][0]["id"], FRAMEWORK["levels"][0]["id"]
        for lang in ("de", "en"):
            for argv in (["triage"], ["triage", f"{TREE['start']}=unclear"], ["labelling"], ["tool-approval"], ["levels"],
                         ["controls", level], ["gate", gate], ["triggers"]):
                code, out = self.run_main("--lang", lang, *argv)
                self.assertEqual(code, 0, argv)
                self.assertEqual(json.loads(out)["disclaimer"], lg.DISCLAIMER[lang], argv)

    def test_arguments_are_ids_only(self):
        for argv in (["triage", "ai-system=yes=free text"], ["triage", "ai-system=$(id)"],
                     ["gate", "../../etc/passwd"], ["controls", "level 1"], ["--data", "x.json", "levels"]):
            code, out = self.run_main(*argv)
            self.assertEqual((code, out), (2, ""), argv)


if __name__ == "__main__":
    unittest.main()
