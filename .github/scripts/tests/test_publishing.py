"""Publishing drift must fail the member's existing documentation gate."""

import contextlib
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

import gate


@contextlib.contextmanager
def captured_output():
    """Capture stdout/stderr at the file-descriptor level, child processes included."""
    with tempfile.TemporaryFile(mode="w+") as sink:
        saved = [os.dup(1), os.dup(2)]
        try:
            for stream in (sys.stdout, sys.stderr):
                stream.flush()
            os.dup2(sink.fileno(), 1)
            os.dup2(sink.fileno(), 2)
            captured: list[str] = []
            yield captured
        finally:
            for stream in (sys.stdout, sys.stderr):
                stream.flush()
            os.dup2(saved[0], 1)
            os.dup2(saved[1], 2)
            for fd in saved:
                os.close(fd)
        sink.seek(0)
        captured.append(sink.read())


class PublishingDriftTests(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        for name in (
            "scripts/gate/identity.py",
            "docs/workflows/record-identity.schema.json",
            "docs/workflows/publishing.md",
            ".github/gnn-pin.json",
        ):
            destination = self.root / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(gate.ROOT / name, destination)

    def check_links(self) -> int:
        # Capture the arm's report (including the identity child process) so
        # expected failures here do not read like real failures of the gate.
        with captured_output() as output, patch.object(gate, "ROOT", self.root), patch.object(
            gate.archive_checks, "run", return_value=(0, [])
        ):
            status = gate.arm_archive(("links",), "links")
        self.output = output[0]
        return status

    def test_matching_artifacts_pass(self) -> None:
        self.assertEqual(self.check_links(), 0)

    def test_changed_artifact_fails_docs_gate(self) -> None:
        for name in (
            "scripts/gate/identity.py",
            "docs/workflows/record-identity.schema.json",
            ".github/gnn-pin.json",
        ):
            with self.subTest(artifact=name):
                path = self.root / name
                original = path.read_bytes()
                try:
                    path.write_bytes(original + b"\n")
                    self.assertEqual(self.check_links(), 1)
                    self.assertIn("the copy drifted from the canonical artifact", self.output)
                finally:
                    path.write_bytes(original)
