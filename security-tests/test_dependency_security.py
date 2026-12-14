"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def declared(path, package):
    manifest = json.loads((ROOT / path).read_text(encoding="utf-8"))
    return [manifest[group][package] for group in
            ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies")
            if package in manifest.get(group, {})]


class DependencySecurity(unittest.TestCase):
    def test_http_proxy_agent(self):
        values = declared("package.json", "http-proxy-agent")
        self.assertTrue(values, "Missing http-proxy-agent")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.1.0"))

    def test_http_proxy_agent_lock(self):
        values = [json.loads((ROOT / "npm-shrinkwrap.json").read_text())["dependencies"]["http-proxy-agent"]["version"]]
        self.assertTrue(values, "Missing http-proxy-agent lock")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.1.0"))

    def test_https_proxy_agent(self):
        values = declared("package.json", "https-proxy-agent")
        self.assertTrue(values, "Missing https-proxy-agent")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.2.3"))

    def test_https_proxy_agent_lock(self):
        values = [json.loads((ROOT / "npm-shrinkwrap.json").read_text())["dependencies"]["https-proxy-agent"]["version"]]
        self.assertTrue(values, "Missing https-proxy-agent lock")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.2.3"))

    def test_mime(self):
        values = declared("package.json", "mime")
        self.assertTrue(values, "Missing mime")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.4.6"))

    def test_mime_lock(self):
        values = [json.loads((ROOT / "npm-shrinkwrap.json").read_text())["dependencies"]["mime"]["version"]]
        self.assertTrue(values, "Missing mime lock")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.4.6"))

    def test_clean_css(self):
        values = declared("package.json", "clean-css")
        self.assertTrue(values, "Missing clean-css")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.3"))

    def test_clean_css_lock(self):
        values = [json.loads((ROOT / "npm-shrinkwrap.json").read_text())["dependencies"]["clean-css"]["version"]]
        self.assertTrue(values, "Missing clean-css lock")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.2.3"))

    def test_minimatch(self):
        values = declared("package.json", "minimatch")
        self.assertTrue(values, "Missing minimatch")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.0.2"))

    def test_minimatch_lock(self):
        values = [json.loads((ROOT / "npm-shrinkwrap.json").read_text())["dependencies"]["minimatch"]["version"]]
        self.assertTrue(values, "Missing minimatch lock")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.0.2"))

    def test_uglify_js(self):
        values = declared("package.json", "uglify-js")
        self.assertTrue(values, "Missing uglify-js")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.10.3"))

    def test_uglify_js_lock(self):
        values = [json.loads((ROOT / "npm-shrinkwrap.json").read_text())["dependencies"]["uglify-js"]["version"]]
        self.assertTrue(values, "Missing uglify-js lock")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.10.3"))


if __name__ == "__main__":
    unittest.main()
