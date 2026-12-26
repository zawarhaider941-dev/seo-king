"""Unit tests for seo-king tools. Run: python3 -m unittest discover -s tests -v
(or pytest tests/). Stdlib only."""
import importlib.util, json, os, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = os.path.join(ROOT, "tests", "fixtures")


def load(name):
    spec = importlib.util.spec_from_file_location(
        name, os.path.join(ROOT, "tools", name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read(name):
    with open(os.path.join(FIX, name), encoding="utf-8") as f:
        return f.read()


class MetaSchema(unittest.TestCase):
    mod = load("meta_schema_auditor")

    def test_good_page_scores_high(self):
        r = self.mod.audit(read("good.html"), "https://acme-dental.example/")
        self.assertGreaterEqual(r["score"], 90)
        self.assertIn("Dentist", r["schema_types"])
        self.assertEqual(len(r["h1"]), 1)

    def test_bad_page_flags(self):
        r = self.mod.audit(read("bad.html"))
        codes = {i["code"] for i in r["issues"]}
        self.assertTrue({"noindex", "jsonld_invalid", "h1_multiple",
                         "meta_description_missing"} <= codes)
        self.assertLess(r["score"], 60)


class SitemapRobots(unittest.TestCase):
    mod = load("sitemap_robots_checker")

    def test_parse_and_rules(self):
        robots = self.mod.parse_robots(read("robots.txt"))
        self.assertEqual(robots["sitemaps"], ["https://acme-dental.example/sitemap.xml"])
        self.assertFalse(self.mod.is_allowed(robots, "*", "/admin/secret/"))
        self.assertTrue(self.mod.is_allowed(robots, "*", "/admin/public/page"))
        self.assertFalse(self.mod.is_allowed(robots, "*", "/private"))
        self.assertTrue(self.mod.is_allowed(robots, "*", "/private-page"))
        self.assertFalse(self.mod.is_allowed(robots, "GPTBot", "/"))

    def test_consistency_issues(self):
        r = self.mod.check(read("robots.txt"),
                           open(os.path.join(FIX, "sitemap.xml"), "rb").read())
        codes = {i["code"] for i in r["issues"]}
        self.assertTrue({"sitemap_url_blocked_by_robots", "sitemap_non_https",
                         "sitemap_duplicates", "sitemap_bad_lastmod"} <= codes)
        self.assertFalse(r["ai_bot_access_root"]["GPTBot"])
        self.assertTrue(r["ai_bot_access_root"]["ClaudeBot"])


class LinkGraph(unittest.TestCase):
    mod = load("internal_link_graph")

    def test_orphan_depth_broken(self):
        nodes, edges = self.mod.graph_from_dir(os.path.join(FIX, "site"))
        r = self.mod.analyze(nodes, edges)
        self.assertEqual(r["orphans"], ["orphan.html"])
        self.assertIn("missing.html", r["broken_targets"])
        depths = {p["page"]: p["depth"] for p in r["pages"]}
        self.assertEqual(depths["index.html"], 0)
        self.assertEqual(depths["services/implants.html"], 1)
        self.assertEqual(r["generic_anchor_count"], 1)


class KeywordCluster(unittest.TestCase):
    mod = load("keyword_cluster")

    def test_clusters_and_intent(self):
        kws = self.mod.read_keywords(read("keywords.csv"))
        r = self.mod.cluster(kws, cities=["Multan"])
        self.assertEqual(r["keyword_count"], 11)
        self.assertLess(r["cluster_count"], 11)
        self.assertEqual(self.mod.intent("buy shoes online"), "transactional")
        self.assertEqual(self.mod.intent("best dentist reviews"), "commercial")
        self.assertTrue(any(c["local"] for c in r["clusters"]))
        csv_out = self.mod.to_csv(r)
        self.assertIn("pillar", csv_out)


class LocalChecklist(unittest.TestCase):
    mod = load("local_seo_checklist")

    def test_dentist_multan(self):
        r = self.mod.build("dentist", "Multan", "Acme Dental")
        self.assertEqual(r["schema_type"], "Dentist")
        text = self.mod.to_markdown(r)
        self.assertIn("Multan", text)
        self.assertIn("Google Business Profile", text)
        self.assertGreater(r["item_count"], 20)


class Cwv(unittest.TestCase):
    mod = load("cwv_parser")

    def test_field_p75_verdicts(self):
        r = self.mod.parse(json.loads(read("psi.json")))
        self.assertEqual(r["metrics"]["LCP"]["verdict"], "needs-improvement")  # 3200 field, not 4100 lab
        self.assertEqual(r["metrics"]["INP"]["verdict"], "good")
        self.assertEqual(r["metrics"]["CLS"]["value"], 0.32)  # CrUX x100 normalised
        self.assertEqual(r["metrics"]["CLS"]["verdict"], "poor")
        self.assertEqual(r["cwv_verdict"], "fail")
        self.assertEqual(r["opportunities"][0]["audit"], "unused-javascript")
        self.assertTrue(r["metrics"]["CLS"]["fixes"])


class Geo(unittest.TestCase):
    mod = load("geo_readiness")

    def test_good_page_high_bad_low(self):
        good = self.mod.score(read("good.html"), "https://acme-dental.example/",
                              "User-agent: *\nAllow: /\n")
        self.assertGreaterEqual(good["score"], 80)
        bad = self.mod.score(read("bad.html"), "", read("robots.txt"))
        self.assertLess(bad["score"], 50)
        self.assertFalse(bad["ai_bot_access"]["GPTBot"])


class CliHelp(unittest.TestCase):
    def test_every_tool_help_works(self):
        for name in ("meta_schema_auditor", "sitemap_robots_checker",
                     "internal_link_graph", "keyword_cluster",
                     "local_seo_checklist", "cwv_parser", "geo_readiness"):
            out = subprocess.run([sys.executable, os.path.join(ROOT, "tools", name + ".py"),
                                  "--help"], capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, name)
            self.assertIn("usage", out.stdout.lower(), name)


if __name__ == "__main__":
    unittest.main()

class ExpertStack(unittest.TestCase):
    def test_crawler_fixture(self):
        mod=load("site_crawler")
        r=mod.crawl(os.path.join(FIX,"site"))
        self.assertGreaterEqual(r["pages"],3)
        self.assertIn("orphan.html",r["orphans"])
    def test_schema_validator(self):
        mod=load("schema_validator")
        r=mod.validate(read("good.html"))
        self.assertGreaterEqual(r["blocks"],1)
    def test_expert_stack_grid(self):
        mod=load("expert_stack")
        self.assertEqual(mod.local_grid_score([1,2,3])["share_of_local_voice_pct"],100.0)
        self.assertEqual(mod.expert_registry()["tools_documented"],41)
