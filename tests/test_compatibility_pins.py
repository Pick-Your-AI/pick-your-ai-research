"""Identity checks use synthetic sibling packages, not real consumer behavior."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('pins', Path(__file__).resolve().parents[1] / 'scripts/check_compatibility_pins.py')
pins = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pins)


class CandidateIdentityTests(unittest.TestCase):
    def test_exact_pilot_pins(self):
        data = json.loads(pins.PINS.read_text())
        self.assertEqual(data['research'], {'commit': 'd4bdca479f78439b3b98e7418b37acbaccbaa63c', 'path': 'contracts/v1', 'version': '1.0.0', 'manifest_sha256': 'ef6d5801eec10f3169e2bf84653e7026b33088e305a987991ec52faadcd7f554'})
        self.assertEqual(data['website'], {'commit': '5430228e2e23a8fd18dd525b789071aa48313d41', 'vendor_provenance_sha256': '85f1cb37aa4ce6a954935535b713b7a4d97a10b7ef5358390c2acceeb8d2b1e5', 'sidecar_provenance_sha256': 'd1749b21c16cbb1ae5df50d86e5204b918bdb403fc2c935ca5453335b6bff14b', 'sidecar_commit': 'd3548b303eaea7450615848db056f33f97d2cea6', 'sidecar_sha256': '526af0435348c025d041a21a81fc574c3e0797a307768c79ff36bc444a66f623'})

    def test_full_check_rejects_changed_website_artifacts(self):
        manifest = json.dumps({'contract_version': '1.0.0'}).encode()
        sidecar = b'synthetic sidecar'
        sha = lambda b: hashlib.sha256(b).hexdigest()
        vendor = json.dumps({'sourceSha': 'a' * 40, 'sourcePath': 'contracts/v1', 'contractVersion': '1.0.0'}).encode()
        provenance = json.dumps({'sourceSha': 'c' * 40, 'sha256': sha(sidecar)}).encode()
        config = {'research': {'commit': 'a' * 40, 'path': 'contracts/v1', 'version': '1.0.0', 'manifest_sha256': sha(manifest)}, 'website': {'commit': 'b' * 40, 'vendor_provenance_sha256': sha(vendor), 'sidecar_provenance_sha256': sha(provenance), 'sidecar_commit': 'c' * 40, 'sidecar_sha256': sha(sidecar)}}
        with tempfile.TemporaryDirectory() as tmp:
            config_path = Path(tmp) / 'pins.json'
            config_path.write_text(json.dumps(config))
            objects = {('research', 'a' * 40, 'contracts/v1/IMPORT_MANIFEST.json'): manifest, ('website', 'b' * 40, 'contracts/PROVENANCE.json'): vendor, ('website', 'b' * 40, 'contracts/display-labels/PROVENANCE.json'): provenance, ('website', 'b' * 40, 'contracts/v1/IMPORT_MANIFEST.json'): manifest, ('website', 'b' * 40, 'contracts/display-labels/v1.0.0.json'): sidecar}
            def run():
                pins.check('research', 'website', 'a' * 40, 'contracts/v1', '1.0.0', sha(manifest))
            with patch.object(pins, 'PINS', config_path), patch.object(pins, 'blob', side_effect=lambda *args: objects[args]):
                run()
                for key in list(objects)[1:]:
                    old = objects[key]
                    objects[key] = b'changed'
                    with self.assertRaises((ValueError, json.JSONDecodeError)):
                        run()
                    objects[key] = old

    def test_sibling_version_cannot_stand_in_for_candidate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(['git', '-C', tmp, *args], stderr=subprocess.DEVNULL).decode().strip()
            git('init', '-q')
            for name, version in [('v1', '1.0.0'), ('v2', '2.0.0')]:
                directory = root / 'contracts' / name
                directory.mkdir(parents=True)
                (directory / 'IMPORT_MANIFEST.json').write_text(json.dumps({'contract_version': version}))
            git('add', '.')
            git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid', '-c', 'commit.gpgsign=false', 'commit', '-qm', 'synthetic')
            commit = git('rev-parse', 'HEAD')
            tree = git('rev-parse', commit + '^{tree}')
            with self.assertRaises(ValueError):
                pins.blob(root, tree, 'contracts/v1/IMPORT_MANIFEST.json')
            v2 = (root / 'contracts/v2/IMPORT_MANIFEST.json').read_bytes()
            sha = hashlib.sha256(v2).hexdigest()
            pins.candidate(root, commit, 'contracts/v2', '2.0.0', sha)
            with self.assertRaises(ValueError):
                pins.candidate(root, commit, 'contracts/v1', '2.0.0', sha)
            with self.assertRaises(ValueError):
                pins.candidate(root, commit, 'contracts/v2', '1.0.0', sha)
            with self.assertRaises(ValueError):
                pins.candidate(root, commit, 'contracts/v2', '2.0.0', '0' * 64)


if __name__ == '__main__':
    unittest.main()
