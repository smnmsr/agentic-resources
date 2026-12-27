from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import curate


def aa(name="Example 2 (High)", slug="example-2-high", score=50, cost=1):
    return {"id": slug, "name": name, "slug": slug,
            "evaluations": {"artificial_analysis_intelligence_index": score},
            "artificial_analysis_intelligence_index_cost": {"cost_per_task": {"total_cost": cost}}}


def model(mid="example-2", **kwargs):
    return {"id": mid, "name": mid, "type": "chat",
            "cost": {"text": {"input": {"price": 1}, "output": {"price": 2}}},
            "capabilities": {"reasoning": {"supported": True, "effort": ["high", "low"]}}, **kwargs}


def aa_page(page, total_pages):
    return {"intelligence_index_version": 5,
            "data": [aa(slug=f"model-{page}-{i}") for i in range(25)],
            "pagination": {"page": page, "total_pages": total_pages, "has_more": page < total_pages}}


class CurateTests(unittest.TestCase):
    def test_model_config_enables_only_curated_aliases(self):
        catalog = [model("gpt-example"), model("cheap-example"), model("unmatched")]
        catalogs = {"Go": catalog, "Paid": catalog}
        public = {"Go": catalog + [model("public-only")], "Paid": catalog}
        policy = {"allowed": {channel: ["gpt-example", "cheap-example", "unmatched"] for channel in catalogs}}
        client = {p: {"models": {"client-only": {}}} for p in ("opencode", "opencode-go")}
        # Both on the frontier and in the same band; only the stronger one is picked.
        aa_models = [aa("GPT Example (High)", "gpt-example-high", score=50, cost=1),
                     aa("Cheap Example (Low)", "cheap-example-low", score=42, cost=0.5)]
        config = curate.model_config(aa_models, catalogs, public, policy, client)
        for channel, provider in (("Go", "opencode-go"), ("Paid", "opencode")):
            with self.subTest(channel=channel):
                models = config["providers"][provider]["models"]
                alias = f"{channel.lower()}-strong"
                self.assertEqual([mid for mid, entry in models.items() if not entry["disabled"]], [alias])
                for mid in ("gpt-example", "cheap-example", "unmatched", "client-only"):
                    self.assertTrue(models[mid]["disabled"])
                self.assertEqual(models[alias]["modelID"], "gpt-example")
                self.assertEqual(models[alias]["name"], f"{channel} Strong (GPT Example (High))")
                self.assertIn(alias, models)
                self.assertEqual(models[alias]["settings"], {"reasoningEffort": "high"})
        self.assertTrue(config["providers"]["opencode-go"]["models"]["public-only"]["disabled"])
        self.assertEqual(config["model"], curate.DEFAULT_MODEL)

    def test_openai_compatible_catalog_models_keep_supported_max_effort(self):
        for mid, name in (
            ("deepseek-v4.1-flash", "DeepSeek V4.1 Flash"),
            ("kimi-k3.1-pro", "Kimi K3.1 Pro"),
        ):
            with self.subTest(model=mid):
                catalog = [model(
                    mid,
                    api={"chat-completions": {"sdk": {
                        "opencodeai": "@opencode/ai/providers/openai-compatible",
                    }}},
                    capabilities={"reasoning": {"supported": True, "effort": ["low", "high", "max"]}},
                )]
                config = curate.model_config(
                    [aa(f"{name} (Max)", f"{mid}-max")],
                    {"Go": catalog}, {"Go": catalog}, {"allowed": {"Go": [mid]}},
                )
                alias = config["providers"]["opencode-go"]["models"]["go-strong"]
                self.assertEqual(alias["modelID"], mid)
                self.assertEqual(alias["settings"], {"reasoningEffort": "max"})

    def test_api_package_requires_unambiguous_metadata(self):
        packages = {
            "chat": {"sdk": {"opencodeai": "@opencode/ai/providers/openai-compatible"}},
            "messages": {"sdk": {"opencodeai": "@opencode/ai/providers/anthropic"}},
        }
        self.assertIsNone(curate.opencode_api_package({"api": packages}))

    def test_report_ignores_only_generated_date(self):
        report = curate.render(5, [aa()], {"Go": [model()]}, "2026-11-10")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "MODELS.md"
            curate.write_report(path, report)
            self.assertEqual(path.read_text(), report)
            tomorrow = report.replace(" · 2026-11-10 · ", " · 2026-11-11 · ")
            curate.write_report(path, tomorrow)
            self.assertEqual(path.read_text(), report)
            for changed in (tomorrow.replace("v5.0", "v5.1"),
                            tomorrow.replace("1 scored", "2 scored"),
                            tomorrow.replace("| 50 |", "| 51 |"),
                            tomorrow + "Privacy reviewed 2026-11-11.\n"):
                path.write_text(report)
                curate.write_report(path, changed)
                self.assertEqual(path.read_text(), changed)

    def test_frontier_change_is_written_when_pick_stays_same(self):
        catalog = [model(), model("cheap-example")]
        catalogs = {"Go": catalog, "Paid": catalog}
        policy = {"allowed": {channel: [m["id"] for m in catalog] for channel in catalogs},
                  "verified_on": "2026-11-10", "sources": {}}
        before = [aa()]
        after = before + [aa("Cheap Example (High)", "cheap-example-high", score=45, cost=0.5)]
        self.assertEqual(curate.shortlist(curate.intersect(catalog, before)[0], "Go"),
                         curate.shortlist(curate.intersect(catalog, after)[0], "Go"))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "MODELS.md"
            plots = Path(directory) / "plots"
            curate.write_report(path, curate.render(5, before, catalogs, "2026-11-10", policy))
            curate.write_plots(before, catalogs, policy, plots)
            old_report, old_plot = path.read_text(), (plots / "go.svg").read_text()
            curate.write_report(path, curate.render(5, after, catalogs, "2026-11-11", policy))
            curate.write_plots(after, catalogs, policy, plots)
            self.assertNotEqual(path.read_text(), old_report)
            self.assertNotEqual((plots / "go.svg").read_text(), old_plot)

    def test_alias_settings_and_empty_frontier_fail_closed(self):
        claude = curate.alias_settings({"id": "claude-haiku-5-5", "effort": "high"})
        self.assertIn("effort", claude)
        gemini = curate.alias_settings({"id": "gemini-4-argon", "effort": "high"})
        self.assertIn("thinkingConfig", gemini)
        with self.assertRaises(ValueError):
            curate.alias_settings({
                "id": "unknown", "effort": "high",
                "api_package": "@opencode/ai/providers/unreviewed",
            })
        with self.assertRaisesRegex(ValueError, "Unreviewed alias effort"):
            curate.alias_settings({"id": "unknown", "effort": "ultra"})
        with self.assertRaises(ValueError):
            curate.model_config([], {"Go": []}, {"Go": []}, {"allowed": {"Go": []}})
        with self.assertRaisesRegex(ValueError, "No Go frontier"):
            curate.model_config([aa("Unmatched")], {"Go": [model()]}, {"Go": [model()]},
                                {"allowed": {"Go": ["example-2"]}})

    def points(self, values):
        return [{"id": str(i), "slug": str(i), "aa_name": f"Model {i}", "cost": cost, "score": score}
                for i, (cost, score) in enumerate(values)]

    def test_hull_removes_unsupported_and_collinear_points(self):
        points = self.points([(1, 10), (2, 11), (4, 20), (8, 25), (16, 30)])
        self.assertEqual([p["score"] for p in curate.upper_hull(points)], [10, 30])
        self.assertEqual(curate.upper_hull(points[::-1]), curate.upper_hull(points))

    def test_hull_ties_and_empty(self):
        self.assertEqual(curate.upper_hull([]), [])
        points = self.points([(1, 10), (1, 10), (2, 20)])
        self.assertEqual(len(curate.upper_hull(points)), 2)

    def test_knee_per_band_and_endpoint_fallback(self):
        points = self.points([(1, 10), (2, 24), (4, 35), (8, 43), (16, 48), (32, 51)])
        picks = curate.shortlist(points, "Go")
        self.assertEqual([(tier, p["score"]) for tier, p in picks],
                         [("Nano", 10), ("Small", 24), ("Medium", 35), ("Strong", 48)])
        self.assertEqual(curate.shortlist(points[:1], "Paid"), [("Nano", points[0])])
        self.assertEqual(curate.shortlist([], "Go"), [])

    def test_near_equivalent_candidates_across_band_boundary(self):
        points = self.points([(1, 24), (2, 26), (8, 31), (32, 35)])
        picks = curate.shortlist(points, "Go")
        self.assertEqual([p["score"] for _, p in picks], [24, 31])
        self.assertLessEqual(len(picks), 3)

    def test_current_paid_examples(self):
        points = self.points([(0.0051, 9.7), (0.0422, 18.5), (0.0438, 18.6),
                              (0.0729, 21.4), (0.0918, 24.6), (0.152, 27.9),
                              (0.1586, 29.9), (0.1615, 34.8), (0.3594, 46.3),
                              (0.591, 50.3), (0.764, 52.5), (1.2721, 54.6),
                              (3.2386, 54.8), (3.6589, 55.3), (3.8026, 56.4),
                              (6.0472, 57.4), (9.0784, 61.8), (14.8286, 62.2), (26.5386, 64.6)])
        picks = curate.shortlist(points, "Paid")
        self.assertIn(points[7], [p for _, p in picks])
        self.assertNotIn(points[12], [p for _, p in picks])
        self.assertEqual(len(picks), 5)
        self.assertEqual(picks[0], ("Nano", points[0]))
        self.assertIn("| Medium | 8 |", "\n".join(curate.selection_table(points, "Paid")))

    def test_privacy_unknown_and_contributor_excluded(self):
        policy = {"allowed": {"Go": ["example-2"]}}
        allowed, excluded = curate.filter_privacy(
            [model(), model("example-2-contributor"), model("new-model")], "Go", policy)
        self.assertEqual([m["id"] for m in allowed], ["example-2"])
        self.assertEqual(excluded, ["example-2-contributor", "new-model"])

    def test_actual_policy_channel_specific(self):
        import json
        policy = json.loads((curate.HERE / "privacy.json").read_text())
        self.assertFalse(curate.filter_privacy([model("deepseek-v4-pro")], "Go", policy)[0])
        self.assertTrue(curate.filter_privacy([model("deepseek-v4-pro")], "Paid", policy)[0])
        for channel in ("Go", "Paid"):
            self.assertFalse(curate.filter_privacy([model("longcat-2.5-free")], channel, policy)[0])
            self.assertFalse(curate.filter_privacy([model("iceman-contributor-free")], channel, policy)[0])

    def test_privacy_before_frontier_and_offers(self):
        policy = {"allowed": {"Go": []}, "verified_on": "2026-11-10", "sources": {}}
        report = curate.render(5, [aa()], {"Go": [model()]}, "2026-11-10", policy)
        self.assertIn("0 frontier points", report)
        self.assertNotIn("https://artificialanalysis.ai/models/example-2-high", report)
        self.assertIn("## Privacy filter", report)

    def test_frontier_and_ties(self):
        points = [{"id": str(i), "slug": str(i), "cost": cost, "score": score}
                  for i, (cost, score) in enumerate([(1, 10), (2, 9), (2, 20), (1, 10), (3, 20)])]
        self.assertEqual([p["id"] for p in curate.frontier(points)], ["0", "3", "2"])

    def test_versions_not_erased(self):
        entries, missing, _ = curate.intersect([model()], [aa("Example 2.1 (High)")])
        self.assertFalse(entries)
        self.assertEqual(len(missing), 1)

    def test_efforts_kept_and_supported(self):
        entries, missing, _ = curate.intersect([model()], [aa(), aa("Example 2 (Low)", "example-2-low"),
                                                        aa("Example 2 (Max)", "example-2")])
        self.assertEqual([e["effort"] for e in entries], ["high", "low"])
        self.assertFalse(missing)

    def test_missing_invalid_and_zero_cost(self):
        for value in [None, 0, -1, float("nan"), float("inf"), True]:
            self.assertFalse(curate.intersect([model()], [aa(cost=value)])[0])

    def test_free_is_separate(self):
        m = model()
        m["cost"]["text"] = {"input": {"price": 0}, "output": {"price": 0}}
        entries, _, offers = curate.intersect([m], [aa()])
        self.assertFalse(entries)
        self.assertTrue(offers[0]["free"])

    def test_nested_pricing_rules(self):
        m = model()
        m["cost"]["multipliers"] = [{"when": {"date": {"gte": "2026-12-01"}}, "factor": 2}]
        entries, _, offers = curate.intersect([m], [aa()])
        self.assertEqual(entries[0]["cost"], 1)
        self.assertEqual(offers[0]["factor"], 2)
        m["cost"]["multipliers"][0]["when"] = {"utc_hours": {"gte": "01:00"}}
        self.assertEqual(curate.price_rules(m)[1], 1)

    def test_free_counterpart(self):
        paid = model()
        free = model("example-2-free")
        free["cost"]["text"] = {"input": {"price": 0}, "output": {"price": 0}}
        _, _, offers = curate.intersect([free, paid], [aa()])
        self.assertIn("`example-2`", offers[0]["counterpart"])

    @patch("curate.fetch")
    def test_pagination(self, fetch):
        fetch.side_effect = [aa_page(1, 2), aa_page(2, 2)]
        self.assertEqual(len(curate.fetch_aa("unused")[1]), 50)
        self.assertIn("page=2", fetch.call_args.args[0])

    @patch("curate.fetch")
    def test_incomplete_or_inconsistent_collection_fails(self, fetch):
        second_version = aa_page(2, 2)
        second_version["intelligence_index_version"] = 6
        premature_end = aa_page(1, 2)
        premature_end["pagination"]["has_more"] = False
        repeated_ids = aa_page(2, 2)
        repeated_ids["data"] = aa_page(1, 2)["data"]
        empty_page = aa_page(1, 1)
        empty_page["data"] = []
        cases = [
            [aa_page(1, 1)],  # Only 25 scored configurations.
            [aa_page(1, 2), second_version],
            [premature_end],
            [aa_page(1, 2), aa_page(2, 3)],  # Total changed between pages.
            [aa_page(2, 2)],  # Wrong starting page.
            [aa_page(1, 2), repeated_ids],
            [empty_page],
        ]
        for pages in cases:
            with self.subTest(pages=pages), self.assertRaises(ValueError):
                fetch.side_effect = pages
                curate.fetch_aa("unused")

    @patch("curate.fetch")
    def test_score_floor_counts_only_finite_numbers(self, fetch):
        for invalid in (None, True, "50", float("nan"), float("inf")):
            with self.subTest(score=invalid):
                pages = [aa_page(1, 2), aa_page(2, 2)]
                pages[1]["data"][0]["evaluations"]["artificial_analysis_intelligence_index"] = invalid
                fetch.side_effect = pages
                with self.assertRaisesRegex(ValueError, "only 49 scored"):
                    curate.fetch_aa("unused")

    @patch("curate.fetch")
    def test_failed_collection_leaves_outputs_untouched(self, fetch):
        fetch.return_value = aa_page(1, 1)
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "MODELS.md"
            config = Path(directory) / "models.json"
            report.write_text("previous report")
            config.write_text("previous config")
            with patch.dict("os.environ", {"AA_API_KEY": "test", "OPENCODE_API_KEY": "test"}), patch(
                "sys.argv", ["curate.py", "--output", str(report), "--models-output", str(config)]
            ), self.assertRaisesRegex(ValueError, "at least 50"):
                curate.main()
            self.assertEqual(report.read_text(), "previous report")
            self.assertEqual(config.read_text(), "previous config")
            self.assertFalse((Path(directory) / "plots").exists())

    @patch("curate.fetch")
    def test_catalogs_use_workspace_key(self, fetch):
        fetch.side_effect = [{"data": [model()]}, {"data": [model("example-3")]}]
        self.assertEqual(set(curate.fetch_catalogs("oc_test")), {"Go", "Paid"})
        for call in fetch.call_args_list:
            self.assertEqual(call.args[1], {"Authorization": "Bearer oc_test"})

    @patch("curate.fetch")
    def test_empty_catalog_fails(self, fetch):
        fetch.return_value = {"data": []}
        with self.assertRaises(ValueError):
            curate.fetch_catalogs("oc_test")

    def test_report(self):
        report = curate.render(5, [aa()], {"Go": [model()], "Paid": [model()]}, "2026-11-10")
        self.assertIn("## Go frontier", report)
        self.assertIn("## Paid frontier", report)
        self.assertIn("### Curated picks", report)
        self.assertIn("| Strong | 1 | Example 2 (High) |", report)
        self.assertIn("Artificial Analysis", report)
        self.assertIn("Index v5.0", report)
        self.assertIn("Index v5.1", curate.render(5.1, [aa()], {"Go": [model()]}, "2026-11-10"))
        self.assertNotIn("All comparable configurations", report)
        self.assertEqual(report, curate.render(5, [aa()], {"Go": [model()], "Paid": [model()]}, "2026-11-10"))


if __name__ == "__main__":
    unittest.main()
