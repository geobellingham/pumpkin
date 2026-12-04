import unittest
from unittest import mock

from pumpkin import models


class TestHfSearch(unittest.TestCase):
    def test_new_models_are_included(self):
        def fake(path, token=None, timeout=30):
            if "sort=lastModified" in path:
                return [{"id": "ggml-org/Qwen4-35B-A3B-GGUF", "downloads": 3}, {"id": "old/Qwen4-x", "downloads": 900}]
            return [{"id": "old/Qwen4-x", "downloads": 900}]

        with mock.patch.object(models, "_hf_get", fake):
            repos = [r["repo"] for r in models.hf_search("qwen4")]
        self.assertEqual(repos, ["old/Qwen4-x", "ggml-org/Qwen4-35B-A3B-GGUF"])
