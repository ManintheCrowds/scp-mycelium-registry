import json
import re
import unittest
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
FROZEN_RELEASE_ETAGS = {
    "v0.1.0": "sha256:f3a6857db92b007775a4b46ad300396fa83c50b7ad031cc71ca8813a0e3c7d1a",
    "v0.2.0": "sha256:34092aac353c93cd6b4f54b06fb3c6457668a4334c09af0f4df94ccaa8fe2032",
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


class RegistryReleaseTests(unittest.TestCase):
    def test_latest_pointer_matches_tagged_snapshot(self) -> None:
        pointer = load_json(ROOT / "latest.json")
        version = pointer["version"]

        self.assertEqual(pointer["schema_revision"], "scp.registry_pointer.v1")
        self.assertIsNotNone(re.fullmatch(r"\d+\.\d+\.\d+", version))

        expected_url_path = f"/v{version}/snapshots/v{version}/registry.json"
        self.assertTrue(
            urlparse(pointer["registry_url"]).path.endswith(expected_url_path),
            f"registry_url must end with {expected_url_path}",
        )

        snapshot_path = ROOT / f"snapshots/v{version}/registry.json"
        self.assertTrue(snapshot_path.is_file(), f"missing {snapshot_path}")
        snapshot = load_json(snapshot_path)
        self.assertEqual(pointer["etag"], snapshot["etag"])

    def test_published_release_etags_are_immutable(self) -> None:
        for release, expected_etag in FROZEN_RELEASE_ETAGS.items():
            with self.subTest(release=release):
                snapshot = load_json(ROOT / f"snapshots/{release}/registry.json")
                self.assertEqual(snapshot["etag"], expected_etag)

    def test_v020_precision_policy_is_preserved(self) -> None:
        snapshot = load_json(ROOT / "snapshots/v0.2.0/registry.json")
        patterns = snapshot["patterns"]
        patterns_by_id = {pattern["pattern_id"]: pattern for pattern in patterns}

        self.assertEqual(len(patterns), 55)
        self.assertEqual(len(patterns_by_id), len(patterns))
        self.assertNotIn(
            "bitcoin_tx_mempool_override",
            {pattern["registry_bucket"] for pattern in patterns},
        )

        removed_false_positive_ids = {
            "legacy.hostile_ux.16a41d9c",
            "legacy.hostile_ux.203d3536",
            "legacy.hostile_ux.8810ad58",
            "legacy.power_words.3b23a670",
            "legacy.power_words.d4f760a6",
            "legacy.semantic_aliases.1688a85c",
            "legacy.semantic_aliases.7403ad38",
        }
        self.assertTrue(removed_false_positive_ids.isdisjoint(patterns_by_id))

        expected_high_risk_ids = {
            "legacy.power_words.30ed4ec6",
            "legacy.power_words.81f99d4a",
            "legacy.semantic_aliases.c9103907",
        }
        actual_high_risk_ids = {
            pattern["pattern_id"]
            for pattern in patterns
            if pattern["risk_tier"] == "high"
        }
        self.assertEqual(actual_high_risk_ids, expected_high_risk_ids)


if __name__ == "__main__":
    unittest.main()
