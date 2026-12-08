"""CR-P6-004 recovery auditor derived from the published V2 scope audit."""
import ast
from datetime import datetime, timezone
from functools import lru_cache
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import runpy
import shutil
import stat
import subprocess
import sys
import tarfile
from urllib.parse import urlsplit
from zipfile import ZipFile

BASELINE = '0af4a1ff49ccf8fa59c39780d749e15cb5042fc3'
START = 'b93e0ef4ed69343968ff7ae4188d586c0d1485a5'
CORRECTION_START = '66c2b4f97e2b4dbe4e7a01696c89ae5fd0431981'
PREDECESSOR = 'deddc2799464076227173bd2e4890f552ffe64bf'
OWNER_RECORD = 'docs/p6/decisions/CR-P6-002_OWNER_DECISION_2026-11-07.md'
OWNER_SHA256 = 'ad91837ed5b9b45c6dfe24c9783089e19d7d2c14fc0f67fb766229e9be5d9339'
P5_QA = 'src/vde/p5/qa.py'
P5_QA_SHA256 = '8caee87fce7a0c748e2333b8fe3b1b3333fee3548ee78111516a8eac541d8a52'
EVIDENCE_ROOT = 'docs/p6/validation/runtime-20261107-cr-p6-002/'
RETIRED = {
    'tests/p6/scope_policy_v1.json': '0b90083e30783bed6a5420dc7faed7127071b0c2d0023073bf8bb87bbad08207',
    'tests/p6/scope_audit.py': 'a682ed6e27ea901495ca782d7ff7cb0ddb025f16b3f1da20914a717b39d1d050',
    'tests/p6/run_validation.py': '3c74becbb6090a1c59844fe25d047bf4194a25368cd2975d0e3a4553b9d484ad',
}
SOURCES = tuple('src/vde/p6/' + p for p in ('__init__.py', 'orders.py', 'delivery.py', 'ui.py'))
TESTS = tuple('tests/p6/' + p for p in ('__init__.py', 'conftest.py', 'test_acceptance.py', 'scope_audit.py', 'scope_policy_v1.json', 'run_validation.py'))
DOCS = ('docs/p6/README_PILOT.md', 'docs/p6/RELEASE_CHECKLIST.md')
BEFORE = b'from vde.p6.ui import order_panel\norder_panel(result)\n'
AFTER = b'from vde.p6.ui import delivery_panel\ndelivery_panel(result)\n'
AMENDED = (P5_QA, 'tests/p6/test_acceptance.py', 'tests/p6/scope_audit.py',
           'tests/p6/scope_policy_v1.json', 'tests/p6/run_validation.py', *DOCS)
POLICY = dict(format='P6_SCOPE_POLICY_V3R_CR_P6_004', baseline=BASELINE, implementation_start=START,
              source_paths=list(SOURCES), test_paths=list(TESTS), release_paths=list(DOCS),
              app_insert_before_ingestion=BEFORE.decode(), app_append=AFTER.decode(),
              correction_start=CORRECTION_START, owner_record=OWNER_RECORD, owner_sha256=OWNER_SHA256,
              amended_paths=list(AMENDED), p5_qa_path=P5_QA, p5_qa_sha256=P5_QA_SHA256,
              predecessor_commit=PREDECESSOR, retired_policy_audit_sha256=RETIRED,
              evidence_root=EVIDENCE_ROOT,
              tested_p6_commit='245b1ccf5d4212d3f34973e526172f20a4928539',
              tested_p6_tree='0db696f5e14284849f969310fadf4ee585713045',
              published_p6_commit='3cf51e965aa53e0e1a3f368ac663eca413eda8fe',
              published_p6_tree='8f79ef6e8293f73955a16d2f8ea0767ca33523f5',
              recovery_cr_sha256='5318bd07373229d22cab699f59ed2074c00081c18717deb6e33def8ffe91aeed',
              recovery_owner_record='docs/p6/decisions/CR-P6-004_OWNER_DECISION.md',
              recovery_owner_sha256='c33d6929bb539b5665edb2b4b3c932236d5db9a08815bc617dc3ef65f48a4465',
              g4r_commit='c96884c99e13518954a54aaf8986b8799d7db721',
              g4r_tree='fe4844b68c41b5e7242c871a810bf62b633a98f0',
              g4r_decisions_blob='a93274b7653d199e592b68e442cae39092fe1245',
              g4r_decisions_sha256='833dc873d362aaa0b0fb0144effe31a2b5fff0b73c90f1ded088595b1f990fa6',
              g4r_decisions_size_bytes=42028,
              g4r_receipt_sha256='3c6dcc0a4427c916b6607315cc99ee5f8ac1f2158b75f8a7332a0e1821637cf2',
              recovery_modified_paths=['DECISIONS.md', 'docs/p6/RELEASE_CHECKLIST.md',
                                       'tests/p4/approved_governance_pin_v1.json', 'tests/scope_policy.py',
                                       'tests/p4/scope_allowlist_v1.json', 'tests/p6/scope_audit.py',
                                       'tests/p6/scope_policy_v1.json'],
              recovery_added_paths=['docs/p6/decisions/CR-P6-004_OWNER_DECISION.md'],
              recovery_publication_paths=[
                  'docs/p6/validation/integration-recovery-cr-p6-004/' + name
                  for name in ('G4R_RECEIPT.json', 'VALIDATION_REPORT.md', 'EVIDENCE_INDEX.json',
                               'INDEPENDENT_REVIEW.md', 'MANIFEST.sha256')],
              recovery_historical_evidence_roots=['docs/p6/validation/runtime-20261107/', EVIDENCE_ROOT])


M1, M2, M3, M4, M5, M6, M7 = POLICY['recovery_modified_paths']
R1N, = POLICY['recovery_added_paths']
E_RECEIPT, E_REPORT, E_INDEX, E_REVIEW, E_MANIFEST = POLICY['recovery_publication_paths']
G4R = POLICY['g4r_commit']
TESTED = POLICY['tested_p6_commit']
PUBLISHED = POLICY['published_p6_commit']
B0R = 'ca4174c33425f059891561fbd23fe6d60bde7592'
B1R = '2c02465688bf7d530cf7dea028f58b6d44ac6bbf'
G3 = 'd941714bc1d152d0a2189aa954e623460b4e6d03'
G3_PIN_SHA = '95b7c92a417ec06a80f3d4e839e136e00100e4313d1bee021c94f5beda1f0df7'
REGULAR = '100644'
OLD_DECISIONS = ('be002c5b196b3a374c39fe511d2e1c68477723ab', 'c76e162cca8e044dcc78d3f52a52b57fd230592b17249b6048f6f753618b6d18', 40572)
HISTORICAL_ROOTS = POLICY['recovery_historical_evidence_roots']
PUBLICATION_PATHS = set(POLICY['recovery_publication_paths'])
PUBLICATION_ROOT = E_INDEX.rsplit('/', 1)[0] + '/'
RECEIPT_ENV = 'P6_RECOVERY_G4R_RECEIPT'
PUBLICATION_READBACK_ENV = 'P6_RECOVERY_PUBLICATION_READBACK'


class AuditViolation(AssertionError):
    """An identified boundary rejection, distinct from an audit error."""


def require(condition, reason):
    if not condition:
        raise AuditViolation(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(root, *args, data=None):
    env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}
    return subprocess.check_output(['git', '--no-replace-objects', '--no-optional-locks', '-C', str(root), *args],
                                   env=env, input=data, stderr=subprocess.PIPE, timeout=30)


def git_text(root, *args):
    return git(root, *args).decode().strip()


def repository(root):
    require(not any(k.startswith('GIT_') and k != 'GIT_PAGER' for k in os.environ), 'Git environment override')
    require(Path(git_text(root, 'rev-parse', '--show-toplevel')).resolve() == root, 'Wrong Git authority root')
    require(git_text(root, 'rev-parse', '--is-shallow-repository') == 'false', 'Shallow Git history')
    require(git_text(root, 'rev-parse', '--show-object-format') == 'sha1', 'Wrong Git object format')
    require(not git(root, 'for-each-ref', 'refs/replace/'), 'Git replacement refs')
    for option in ('info/grafts', 'objects/info/alternates', 'objects/info/http-alternates', 'objects/pack'):
        path = Path(git_text(root, 'rev-parse', '--path-format=absolute', '--git-path', option))
        if option == 'objects/pack':
            require(not list(path.glob('*.promisor')), 'Incomplete Git history (promisor pack)')
        else:
            require(not os.path.lexists(path), 'Git authority override: ' + option)


def safe_path(name):
    path = PurePosixPath(name)
    return bool(path.parts) and path.as_posix() == name and not path.is_absolute() and '..' not in path.parts and '\\' not in name


def tree_entries(root, ref):
    entries = {}
    for item in git(root, 'ls-tree', '-rz', '--full-tree', ref).split(b'\0')[:-1]:
        header, path = item.decode().split('\t', 1)
        mode, kind, oid = header.split()
        require(safe_path(path) and path not in entries and kind == 'blob' and mode in (REGULAR, '100755'),
                'Git file mode/type differs: ' + path)
        entries[path] = (mode, oid)
    return entries


@lru_cache(maxsize=12)
def frozen(root, ref):
    """Read immutable mode/blob/raw records in one batch per tree."""
    entries = tree_entries(root, ref)
    oids = sorted({oid for mode, oid in entries.values()})
    stream = io.BytesIO(git(root, 'cat-file', '--batch', data=('\n'.join(oids) + '\n').encode()))
    blobs = {}
    for oid in oids:
        found, kind, size = stream.readline().decode().split()
        require(found == oid and kind == 'blob', 'Git blob identity differs: ' + oid)
        raw = stream.read(int(size))
        require(len(raw) == int(size) and stream.read(1) == b'\n', 'Git blob framing differs: ' + oid)
        blobs[oid] = raw
    require(not stream.read(1), 'Extra Git blob data')
    return {path: (mode, oid, blobs[oid]) for path, (mode, oid) in entries.items()}


def regular(path, mode=REGULAR):
    try:
        found = path.lstat().st_mode
        require(stat.S_ISREG(found), 'File type changed: ' + str(path))
        require(mode is None or bool(found & 0o111) == (mode == '100755'), 'File mode changed: ' + str(path))
        return path.read_bytes()
    except OSError as error:
        raise AuditViolation('Missing or unreadable file: ' + str(path)) from error


def canonical_json(obj):
    return (json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=True, allow_nan=False) + '\n').encode()


def strict_json(raw, boundary):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            require(key not in obj, boundary + ': duplicate key ' + key)
            obj[key] = value
        return obj

    def reject_constant(value):
        raise AuditViolation(boundary + ': non-JSON value ' + value)

    try:
        return json.loads(raw.decode('utf-8'), object_pairs_hook=unique, parse_constant=reject_constant)
    except (ValueError, UnicodeError) as error:
        raise AuditViolation(boundary + ': invalid UTF-8/JSON') from error


def parents(root, ref):
    require(git_text(root, 'cat-file', '-t', ref) == 'commit', 'Authority is not a commit: ' + ref)
    return git_text(root, 'rev-list', '--parents', '-1', ref).split()[1:]


def tree_hash(root, ref):
    return git_text(root, 'rev-parse', ref + '^{tree}')


def exact_delta(before, after, *, added=(), modified=()):
    return (after.keys() - before.keys() == set(added) and before.keys() <= after.keys()
            and {path for path in before if before[path] != after[path]} == set(modified))


def verify_base_history(authority, main, tested, published):
    pins = {BASELINE: '4fc1ae50570cea302599270cb172700210466f25',
            START: '3e0c3192fd96ede5648788b0d8b501c1564ab075',
            CORRECTION_START: 'e2f042e339883e0f117e5782f7d35b5bfb94a3a0',
            PREDECESSOR: 'afc4126ccddce4ca4615ac411b1dd6281a98a960',
            TESTED: POLICY['tested_p6_tree'], PUBLISHED: POLICY['published_p6_tree'], G4R: POLICY['g4r_tree']}
    for commit, tree in pins.items():
        require(git_text(authority, 'cat-file', '-t', commit) == 'commit' and tree_hash(authority, commit) == tree,
                'Pinned Git commit/tree differs: ' + commit)
    require(parents(authority, PUBLISHED) == [TESTED] and parents(authority, TESTED) == [CORRECTION_START],
            'Tested/evidence-only ancestry differs')
    for earlier, later in ((BASELINE, START), (START, PREDECESSOR), (PREDECESSOR, CORRECTION_START)):
        git(authority, 'merge-base', '--is-ancestor', earlier, later)
    additions = tested.keys() - main.keys()
    require(len(additions) == 456 and exact_delta(main, tested, added=additions, modified=('src/vde/app.py', P5_QA)),
            'Baseline-to-tested inventory differs')
    evidence = published.keys() - tested.keys()
    require(len(evidence) == 434 and all(path.startswith(EVIDENCE_ROOT) for path in evidence)
            and exact_delta(tested, published, added=evidence), 'Evidence-only inventory differs')


def expected_app(raw):
    needle = b'from vde.ingestion.ui import panel\n'
    require(raw.count(needle) == 1 and raw.endswith(b'export_qa_panel(result)\n'), 'Approved app hooks differ')
    return raw.replace(needle, BEFORE + needle, 1) + AFTER


def verify_recovery_owner(raw):
    boundary = 'Recovery owner record digest/CR mismatch: ' + R1N
    require(len(raw) == 49345 and sha(raw) == POLICY['recovery_owner_sha256'] and b'\r' not in raw
            and not raw.startswith(b'\xef\xbb\xbf') and raw.endswith(b'\n'), boundary)
    cr, suffix = raw[:47528], raw[47528:]
    require(sha(cr) == POLICY['recovery_cr_sha256'], boundary)
    heading = b'\n## Owner authorization receipts\n### CR-P6-004 approval\n'
    separator = b'\n### G4R receipt acceptance\n'
    require(suffix.startswith(heading) and suffix.count(separator) == 1, boundary)
    approval, acceptance = suffix[len(heading):].split(separator, 1)
    require(POLICY['recovery_cr_sha256'].encode() in approval and POLICY['g4r_receipt_sha256'].encode() in acceptance
            and b'\n' not in approval and b'\n' not in acceptance[:-1], boundary)
    return cr


def approved_suffix(cr, start, end):
    section = cr.split(start, 1)[1].split(end, 1)[0]
    payload = section.split(b'```text\n', 1)[1].split(b'```\n', 1)[0]
    require(payload.endswith(b'\n') and not payload.endswith(b'\n\n') and b'\r' not in payload,
            'Invalid literal CR append')
    return b'\n' + payload


def check_append(path, raw, original, suffix):
    label = 'DECISIONS.md' if path == M1 else 'Checklist ' + path
    require(raw[:len(original)] == original, label + ' worktree/authority old prefix differs')
    require(raw[len(original):] == suffix, label + ' worktree/authority exact append differs')


def verify_g4r(authority, baseline, g4r, suffix):
    require(parents(authority, G4R) == [BASELINE] and exact_delta(baseline, g4r, modified=(M1,)),
            'G4R ancestry or M1-only inventory differs')
    old_mode, old_blob, old = baseline[M1]
    require(old_mode == REGULAR and (old_blob, sha(old), len(old)) == OLD_DECISIONS, 'Old DECISIONS.md identity differs')
    mode, blob, raw = g4r[M1]
    check_append(M1, raw, old, suffix)
    require((mode, blob, sha(raw), len(raw)) == (REGULAR, POLICY['g4r_decisions_blob'],
            POLICY['g4r_decisions_sha256'], POLICY['g4r_decisions_size_bytes']), 'G4R governance identity differs')
    reference = os.environ.get(RECEIPT_ENV)
    require(bool(reference) and os.path.lexists(reference), 'Mandatory G4R receipt absent')
    path = Path(reference)
    require(not path.resolve().is_relative_to(authority), 'G4R receipt must be external to the authority tree')
    receipt_raw = regular(path, None)
    require(sha(receipt_raw) == POLICY['g4r_receipt_sha256'], 'Pinned G4R receipt digest differs')
    receipt = strict_json(receipt_raw, 'G4R receipt schema differs')
    expected = dict(repository='1Hoax1/verified-data-extraction', cr_sha256=POLICY['recovery_cr_sha256'],
                    baseline_commit=BASELINE, baseline_tree=tree_hash(authority, BASELINE),
                    approval_commit=G4R, approval_tree=tree_hash(authority, G4R),
                    decisions_blob=blob, decisions_sha256=sha(raw), decisions_size_bytes=len(raw),
                    git_mode=REGULAR, append_sha256=sha(suffix), parent_commits=[BASELINE], changed_paths=[M1])
    require(receipt_raw == canonical_json(receipt) == canonical_json(expected), 'G4R receipt schema, values or serialization differ')
    return receipt, receipt_raw


def pin_records(authority, published, receipt):
    prior = published[M3][2]
    old_fields = strict_json(prior, 'Published governance pin')
    require(sha(prior) == G3_PIN_SHA and prior == canonical_json(old_fields) and old_fields['approval_commit'] == G3,
            'Published governance pin differs')
    require(frozen(str(authority), G3)[M1] == published[M1], 'Old G3 governance authority differs')
    new_fields = ('approval_commit', 'decisions_blob', 'decisions_sha256', 'decisions_size_bytes')
    new_pin = canonical_json(old_fields | {name: receipt[name] for name in new_fields})
    previous, rotated = G3_PIN_SHA.encode(), sha(new_pin).encode()
    previous_m4 = b"GOVERNANCE_PIN_SHA256 = '" + previous + b"'"
    previous_m5 = b'"sha256": "' + previous + b'"'
    m4, m5 = published[M4][2], published[M5][2]
    require(m4.count(previous_m4) == m5.count(previous_m5) == 1
            and strict_json(m5, 'Published companion policy')['governance_pin']['sha256'] == G3_PIN_SHA,
            'Published companion governance pins differ')
    return {M3: new_pin, M4: m4.replace(previous_m4, previous_m4.replace(previous, rotated), 1),
            M5: m5.replace(previous_m5, previous_m5.replace(previous, rotated), 1)}


def verify_pins(raw, expected):
    pin = strict_json(raw[M3], 'Approved governance pin/ancestry mismatch')
    required_pin = strict_json(expected[M3], 'Approved governance pin')
    require(isinstance(pin, dict) and pin.get('approval_commit') == required_pin['approval_commit'],
            'Approved governance pin/ancestry mismatch: ' + M3)
    new_digest = sha(raw[M3]).encode()
    companion = strict_json(raw[M5], 'Three-way governance digest/content mismatch')
    metadata = companion.get('governance_pin') if isinstance(companion, dict) else None
    require(b"GOVERNANCE_PIN_SHA256 = '" + new_digest + b"'" in raw[M4]
            and isinstance(metadata, dict) and metadata.get('sha256') == new_digest.decode(),
            'Three-way governance digest/content mismatch: ' + ', '.join((M3, M4, M5)))
    require(all(raw[path] == valid for path, valid in expected.items()),
            'Three-way governance digest/content mismatch: exact repin bytes')


def verify_source_rules(root, inventory, base):
    source_inventory = {path for path in inventory if path.startswith('src/')}
    allowed = {p for p in base if p.startswith('src/')} | set(SOURCES)
    require(source_inventory == allowed, 'Application inventory differs: ' + str(sorted(source_inventory ^ allowed)))
    forbidden = {'subprocess', 'socket', 'requests', 'sqlite3'}
    for path in SOURCES:
        for node in ast.walk(ast.parse(regular(root / path))):
            if isinstance(node, ast.Import):
                require(all(n.name.split('.')[0] not in forbidden for n in node.names), 'Forbidden runtime backend import: ' + path)
            if isinstance(node, ast.ImportFrom) and not node.level:
                require(node.module.split('.')[0] not in forbidden, 'Forbidden runtime backend import: ' + path)
            if isinstance(node, ast.Call):
                name = ast.unparse(node.func)
                require(name not in ('eval', 'exec', 'compile', '__import__'), 'Generated execution forbidden: ' + path)
                require(not name.endswith(('.approve_brief', '.approve_spec_and_finish', '.complete')),
                        'P6 cannot auto-approve or execute: ' + path)
                if name.endswith('.execute'):
                    require(name.endswith('.connection.execute') and node.args and isinstance(node.args[0], ast.Constant)
                            and isinstance(node.args[0].value, str) and node.args[0].value.lstrip().upper().startswith('SELECT '),
                            'P6 cannot execute business code or mutate SQL: ' + path)


def filesystem(root):
    files = set()

    def walk_error(exc):
        raise AuditViolation('Unreadable worktree inventory: ' + str(exc)) from exc

    for folder, directories, filenames in os.walk(root, onerror=walk_error):
        folder = Path(folder)
        rel = folder.relative_to(root).as_posix()
        evidence = rel == 'docs/p6/validation' or rel.startswith('docs/p6/validation/')
        for name in directories[:]:
            entry = folder / name
            require(not entry.is_symlink(), 'File type changed: ' + str(entry))
            if ((rel == '.' and name in ('.git', '.venv', '.pytest_cache', 'build', 'dist'))
                    or (not evidence and name == '__pycache__')
                    or ((rel == 'src' or rel.startswith('src/')) and name.endswith('.egg-info'))):
                directories.remove(name)
        for name in filenames:
            if not (rel == '.' and name == '.git'):
                files.add((folder / name).relative_to(root).as_posix())
    return files


def verify_index(root, records):
    index = {}
    for item in git(root, 'ls-files', '--stage', '-z').split(b'\0')[:-1]:
        header, path = item.decode().split('\t', 1)
        mode, oid, stage = header.split()
        require(stage == '0' and path not in index, 'Index differs from HEAD: ' + path)
        index[path] = (mode, oid)
    expected = {path: entry[:2] for path, entry in records.items()}
    difference = [p for p in sorted(index.keys() | expected.keys()) if index.get(p) != expected.get(p)]
    require(not difference, 'Index differs from HEAD: ' + ', '.join(difference))


def verify_worktree(root, records, base, original_docs, suffixes, pins):
    inventory = filesystem(root)
    verify_source_rules(root, inventory, base)
    extra = inventory - records.keys()
    require(not extra, 'Closed worktree inventory: unapproved files ' + str(sorted(extra)))
    missing = records.keys() - inventory
    require(not missing, 'Closed worktree inventory: missing files ' + str(sorted(missing)))
    docs = {path: regular(root / path) for path in (M1, M2)}
    for path in docs:
        check_append(path, docs[path], original_docs[path], suffixes[path])
    actual_pins = {path: regular(root / path) for path in pins}
    verify_pins(actual_pins, pins)
    owner = regular(root / R1N)
    verify_recovery_owner(owner)
    policy_raw = regular(root / M7)
    policy = strict_json(policy_raw, 'P6 policy changed')
    require(canonical_json(policy) == canonical_json(POLICY), 'P6 policy changed: fields, values or types')
    known = docs | actual_pins | {R1N: owner, M7: policy_raw}
    for path, (mode, oid, raw) in records.items():
        current = known[path] if path in known else regular(root / path, mode)
        if path == 'src/vde/app.py':
            reason = 'Approved app hooks differ: ' + path
        elif path == P5_QA:
            reason = 'Unapproved P5 QA bytes: ' + path
        elif any(path.startswith(prefix) for prefix in HISTORICAL_ROOTS):
            reason = 'Immutable D historical evidence differs: ' + path
        else:
            reason = 'Protected file changed: ' + path
        require(current == raw, reason)


def manifest_entries(raw, boundary):
    entries = {}
    for row in raw.decode('utf-8').splitlines():
        digest, delimiter, name = row.partition('  ')
        require(delimiter and re.fullmatch('[a-f0-9]{64}', digest) and safe_path(name) and name not in entries,
                boundary + ': malformed or duplicate manifest entry: ' + row)
        entries[name] = digest
    return entries


def historical_evidence(root, published):
    result = {}
    for prefix in HISTORICAL_ROOTS:
        manifest = prefix + 'MANIFEST.sha256'
        entries = manifest_entries(regular(root / manifest), 'Historical evidence manifest')
        names = {path for path in published if path.startswith(prefix)} - {manifest}
        require(set(entries) == names, 'Historical evidence manifest inventory differs: ' + prefix)
        historical = {p: d for p, d in entries.items() if sha(published[p][2]) != d}
        actual = {p: d for p, d in entries.items() if sha(regular(root / p, published[p][0])) != d}
        require(actual == historical and (prefix != EVIDENCE_ROOT or not actual), 'Historical evidence checksum differs: ' + prefix)
        result[prefix] = dict(entries=len(entries), historical_manifest_discrepancies=historical)
    return result


def verify_p4(root, authority):
    # The source was byte-checked against the D verifier with its one approved digest rotation.
    verifier = runpy.run_path(str(authority / M4))['verify_governance_document']
    verifier(root, authority_root=authority if authority != root else None)


def verify_evidence_zip(path):
    boundary = 'Publication evidence archive: ' + path.name
    with ZipFile(path) as archive:
        names = set()
        for entry in archive.infolist():
            mode = stat.S_IFMT(entry.external_attr >> 16)
            require(safe_path(entry.filename) and entry.filename not in names and not entry.is_dir()
                    and mode in (0, stat.S_IFREG), boundary + ': unsafe or duplicate member')
            names.add(entry.filename)
        require('SHA256SUMS' in names, boundary + ': missing SHA256SUMS')
        manifest = archive.read('SHA256SUMS')
        entries = manifest_entries(manifest, boundary)
        require(set(entries) == names - {'SHA256SUMS'} and list(entries) == sorted(entries)
                and b'\r' not in manifest and manifest.endswith(b'\n'), boundary + ': manifest coverage or format differs')
        for name, digest in entries.items():
            with archive.open(name) as stream:
                require(hashlib.file_digest(stream, 'sha256').hexdigest() == digest, boundary + ': member hash differs: ' + name)


def valid_reference(reference):
    if not isinstance(reference, str) or not reference.strip() or any(ord(char) < 32 or ord(char) == 127 for char in reference):
        return False
    try:
        parsed = urlsplit(reference)
    except ValueError:
        return False
    return parsed.username is None and parsed.password is None and not re.search(
        r'(?:^|[&;])(?:.*(?:token|secret|signature|credential|password|api[_-]?key))=', parsed.query, re.IGNORECASE)


def publication_artifacts(artifacts, root, authority, candidate, cr, receipt_raw):
    """Use bytes already retrieved by a reviewer, without accessing storage URLs.

    The offline readback register maps indexed names to absolute local paths and
    the locations from which they were retrieved. Its artifact_classes maps the
    eight section 10 class numbers to those indexed names. This register is an
    external verification input. It neither alters the index nor supplies owner
    authorization. The reviewer confirms provenance, meaning and durability.
    """
    reference = os.environ.get(PUBLICATION_READBACK_ENV)
    require(bool(reference) and os.path.lexists(reference), 'Publication external artifact readback absent')
    path = Path(reference)
    require(not path.resolve().is_relative_to(root) and not path.resolve().is_relative_to(authority),
            'Publication artifact readback must be external')
    register = strict_json(regular(path, None), 'Publication external readback')
    require(isinstance(register, dict) and set(register) == {'artifact_classes', 'files'}, 'Publication readback fields differ')
    classes, files = register['artifact_classes'], register['files']
    require(isinstance(classes, dict) and set(classes) == set('12345678') and isinstance(files, dict)
            and files.keys() == artifacts.keys(), 'Publication external artifact inventory differs')
    for number, names in classes.items():
        require(isinstance(names, list) and names and all(isinstance(n, str) and n in artifacts for n in names)
                and len(set(names)) == len(names), 'Publication evidence class absent or invalid: ' + number)
    require(set().union(*map(set, classes.values())) == set(artifacts), 'Unclassified publication artifact')
    resolved = {}
    for name, row in files.items():
        require(isinstance(row, dict) and set(row) == {'path', 'storage_reference'}
                and isinstance(row['path'], str) and row['storage_reference'] == artifacts[name]['storage_reference'],
                'Publication retrieved artifact location differs: ' + name)
        local = Path(row['path'])
        require(local.is_absolute() and not local.resolve().is_relative_to(root)
                and not local.resolve().is_relative_to(authority), 'Publication retrieved file must be external: ' + name)
        require(local.is_file() and not local.is_symlink() and local.stat().st_size == artifacts[name]['size_bytes'],
                'Publication retrieved file missing, non-regular or wrong size: ' + name)
        with local.open('rb') as stream:
            require(hashlib.file_digest(stream, 'sha256').hexdigest() == artifacts[name]['sha256'],
                    'Publication retrieved artifact SHA-256 differs: ' + name)
        resolved[name] = local
    require(any(artifacts[name]['sha256'] == sha(cr) for name in classes['1']), 'Publication approved CR missing')
    require(any(artifacts[name]['sha256'] == sha(receipt_raw) for name in classes['2']), 'Publication original G4R receipt missing')
    require(any(artifacts[name]['sha256'] == 'af0f6d484e59a4a3a5ea493db87a5fcd0f81616e7c2196b190dc7e941a8f513b'
                for name in classes['6']), 'Publication original Mac evidence missing')
    bundled = set()
    for name in classes['3']:
        if resolved[name].name.endswith('.bundle') or name.endswith('.bundle'):
            refs = git(authority, 'bundle', 'list-heads', str(resolved[name])).decode().splitlines()
            bundled.update(row.split()[0] for row in refs)
    require({G4R, B1R, candidate} <= bundled, 'Publication G4R, integration or candidate bundle missing')
    archives = [resolved[name] for name in classes['5'] if name.lower().endswith('.zip')]
    require(archives, 'Publication raw B3 evidence ZIP missing')
    for archive in archives:
        verify_evidence_zip(archive)


def verify_publication(root, authority, candidate, candidate_tree, cr, receipt_raw):
    require(regular(root / E_RECEIPT) == receipt_raw, 'Publication receipt is not the original')
    for path in (E_REPORT, E_REVIEW):
        require(bool(regular(root / path).decode('utf-8').strip()), 'Empty publication report: ' + path)
    paths = sorted(PUBLICATION_PATHS - {E_MANIFEST})
    manifest = ''.join(f'{sha(regular(root / p))}  {p}\n' for p in paths).encode()
    require(regular(root / E_MANIFEST) == manifest, 'Publication manifest hash, order or inventory differs')
    index = strict_json(regular(root / E_INDEX), 'Publication evidence index')
    keys = {'format', 'tested_commit', 'tested_tree', 'cr_sha256', 'g4r_receipt_sha256', 'artifacts'}
    require(isinstance(index, dict) and index.keys() == keys and index['format'] == 'CR_P6_004_EVIDENCE_INDEX_V1',
            'Publication evidence index fields or format differ')
    require((index['tested_commit'], index['tested_tree']) == (candidate, candidate_tree), 'Publication index exact parent IR differs')
    require((index['cr_sha256'], index['g4r_receipt_sha256']) == (sha(cr), sha(receipt_raw)),
            'Publication index CR or receipt hash differs')
    require(isinstance(index['artifacts'], list), 'Publication artifact index is not an array')
    artifacts = {}
    for entry in index['artifacts']:
        require(isinstance(entry, dict) and entry.keys() == {'name', 'sha256', 'size_bytes', 'storage_reference'},
                'Publication artifact fields differ')
        name = entry['name']
        require(isinstance(name, str) and safe_path(name) and name not in artifacts
                and isinstance(entry['sha256'], str) and re.fullmatch('[a-f0-9]{64}', entry['sha256'])
                and type(entry['size_bytes']) is int and entry['size_bytes'] >= 0 and valid_reference(entry['storage_reference']),
                'Publication artifact identity, hash or storage reference differs')
        artifacts[name] = entry
    publication_artifacts(artifacts, root, authority, candidate, cr, receipt_raw)


def audit(root, *, authority_root=None):
    require(__debug__, 'Python optimized mode is forbidden')
    root = Path(root).resolve()
    authority = Path(authority_root).resolve() if authority_root is not None else root
    repository(authority)
    if root != authority:
        require(not os.path.lexists(root / '.git'), 'Scratch cannot substitute another Git repository')
    base = frozen(str(authority), START)
    main = frozen(str(authority), BASELINE)
    correction = frozen(str(authority), CORRECTION_START)
    predecessor = frozen(str(authority), PREDECESSOR)
    tested = frozen(str(authority), TESTED)
    published = frozen(str(authority), PUBLISHED)
    verify_base_history(authority, main, tested, published)
    require(all(base.get(path) == record for path, record in main.items()), 'Start differs from approved main')
    require(all(published.get(path) == record for path, record in correction.items() if path not in AMENDED),
            'Correction protected bytes or mode differ in D')
    for path, digest in RETIRED.items():
        require(sha(predecessor[path][2]) == digest, 'Retired policy provenance differs: ' + path)
    require(sha(published[OWNER_RECORD][2]) == OWNER_SHA256, 'CR-P6-002 owner decision differs')
    for path, (mode, _, previous) in base.items():
        if path == P5_QA:
            require(published[path][0] == mode and sha(published[path][2]) == P5_QA_SHA256, 'Unapproved P5 QA bytes')
            continue
        expected = expected_app(previous) if path == 'src/vde/app.py' else previous
        require((published[path][0], published[path][2]) == (mode, expected), 'D differs from START boundary: ' + path)

    head = git_text(authority, 'rev-parse', 'HEAD')
    current = frozen(str(authority), head)
    candidate_paths = published.keys() | {R1N}
    publication_paths = {path for path in current if path.startswith(PUBLICATION_ROOT)}
    require(not publication_paths or publication_paths == PUBLICATION_PATHS, 'Publication inventory differs: incomplete or extra member')
    require(current.keys() == candidate_paths | publication_paths, 'Closed Git inventory differs: ' +
            str(sorted(current.keys() ^ (candidate_paths | publication_paths))))
    candidate = head
    if publication_paths:
        parent_list = parents(authority, head)
        require(len(parent_list) == 1, 'Publication exact parent IR differs')
        candidate, = parent_list
    candidate_files = frozen(str(authority), candidate)
    require(candidate_files.keys() == candidate_paths, 'Candidate Git inventory differs')
    if publication_paths:
        require(exact_delta(candidate_files, current, added=PUBLICATION_PATHS)
                and all(current[p][0] == REGULAR for p in PUBLICATION_PATHS), 'Publication delta or mode differs')
    for path in POLICY['recovery_modified_paths'] + [R1N]:
        require(candidate_files[path][0] == REGULAR, 'Git file mode/type differs: ' + path)
    require(parents(authority, candidate) == [B1R] and parents(authority, B1R) == [B0R]
            and parents(authority, B0R) == [G4R, PUBLISHED], 'Exact B0R/B1R/candidate ancestry or parent chain differs')

    cr = verify_recovery_owner(candidate_files[R1N][2])
    suffixes = {M1: approved_suffix(cr, b'\n### 4.1 M1,', b'\n### 4.2 M2,'),
                M2: approved_suffix(cr, b'\n### 4.2 M2,', b'\n## 5. Execution sequence,')}
    original_docs = {M1: main[M1][2], M2: published[M2][2]}
    governance = frozen(str(authority), G4R)
    receipt, receipt_raw = verify_g4r(authority, main, governance, suffixes[M1])
    pins = pin_records(authority, published, receipt)
    merge = frozen(str(authority), B0R)
    require(merge == published | {M1: governance[M1]}, 'B0R inventory differs from D plus accepted M1')
    repin = frozen(str(authority), B1R)
    require(exact_delta(merge, repin, modified=pins) and all(repin[p][0] == REGULAR for p in pins),
            'B1R exact M3–M5 Git delta differs')
    verify_pins({path: repin[path][2] for path in pins}, pins)
    require(exact_delta(repin, candidate_files, added=(R1N,), modified=(M2, M6, M7)), 'Candidate exact staged delta differs')
    protected = {p for p in published if p not in POLICY['recovery_modified_paths']}
    for path in protected:
        require(candidate_files[path] == published[path], 'Immutable D mode/blob/bytes differ: ' + path)
    for path in (M1, M2):
        check_append(path, candidate_files[path][2], original_docs[path], suffixes[path])
    require(regular(Path(__file__)) == candidate_files[M6][2], 'Executing auditor differs from the trusted candidate bytes')
    verify_index(authority, current)
    verify_worktree(authority, current, base, original_docs, suffixes, pins)
    if root != authority:
        verify_worktree(root, current, base, original_docs, suffixes, pins)
    verify_p4(root, authority)
    evidence = historical_evidence(root, published)
    if publication_paths:
        verify_publication(root, authority, candidate, tree_hash(authority, candidate), cr, receipt_raw)
    return dict(result='PASS', mode='publication' if publication_paths else 'candidate',
                candidate_commit=candidate, candidate_tree=tree_hash(authority, candidate), verified_b0r=B0R, verified_b1r=B1R,
                policy_format=POLICY['format'], baseline=BASELINE, implementation_start=START,
                correction_start=CORRECTION_START, p5_qa_sha256=P5_QA_SHA256,
                predecessor_policy_commit=PREDECESSOR, retired_policy_provenance='PASS',
                protected_main_files=len(main), protected_start_files=len(base), protected_correction_files=len(correction),
                protected_published_files=len(protected), historical_evidence=evidence,
                authorized_amended_paths=list(AMENDED), new_runtime_files=len(SOURCES), exact_app_additions=4,
                historical_tests_policies_governance_unchanged=False)


ORIGINAL_PROBES = (
    ('P1_source', 'src/vde/storage.py'), ('P2_source', 'src/vde/ingestion/local.py'),
    ('P3_source', 'src/vde/workflow/service.py'), ('P4_source', 'src/vde/execution/service.py'),
    ('P5_source', 'src/vde/p5/service.py'), ('old_test', 'tests/p5/test_acceptance.py'),
    ('old_policy', 'tests/p5/scope_policy_v1.json'), ('old_audit', 'tests/p5/scope_audit.py'),
    ('P0_schema', 'pecs/pilot_slice_v1/contracts/qa_report.schema.json'),
    ('P0_fixture', 'pecs/pilot_slice_v1/fixtures/P-A_dirty_csv/expected_result.csv'),
    ('dependency', 'pyproject.toml'), ('lock', 'uv.lock'), ('governance', 'DECISIONS.md'),
    ('active_pin', 'tests/p4/approved_governance_pin_v1.json'),
    ('migration', 'src/vde/persistence/migrations/999_p6.sql'),
    ('extra_source', 'src/vde/p6/extra.py'), ('app_extra', 'src/vde/app.py'),
    ('authority_doc', 'docs/p6/decisions/CR-P6-001_OWNER_DECISION_2026-11-06.md'),
    ('historical_evidence', 'docs/p5/validation/runtime-20261106/final-run/p5-runtime/results.xml'),
    ('file_mode', 'src/vde/storage.py'),
    ('unknown_file', 'p6-unapproved.txt'), ('owned_source', 'src/vde/p6/delivery.py'),
    ('new_policy', 'tests/p6/scope_policy_v1.json'),
    ('retired_policy', 'tests/p6/scope_policy_v1.json'),
    ('qa_guard_relaxation', P5_QA), ('qa_other_function', P5_QA),
    ('qa_file_mode', P5_QA),
    ('correction_owner_record', OWNER_RECORD),
    ('old_failed_evidence', 'docs/p6/validation/runtime-20261107/final-run/p6-runtime/results.xml'),
    ('unapproved_evidence_root', 'docs/p6/validation/runtime-unapproved/extra.txt'),
)
OLD_JUNIT = 'docs/p6/validation/runtime-20261107/final-run/p6-runtime/results.xml'
RECOVERY_SCRATCH_PROBES = (
    ('R-N01', 'old-prefix', M1, 'DECISIONS.md worktree/authority old prefix differs'),
    ('R-N02', 'literal-append', M1, 'DECISIONS.md worktree/authority exact append differs'),
    ('R-N03', 'mode', M1, 'File mode changed'),
    ('R-N06', 'old-g3', M3, 'Approved governance pin/ancestry mismatch'),
    ('R-N06', 'wrong-commit', M3, 'Approved governance pin/ancestry mismatch'),
    ('R-N07', 'only-one-companion', M3, 'Three-way governance digest/content mismatch'),
    ('R-N09', 'receipt-absent', None, 'Mandatory G4R receipt absent'),
    ('R-N10', 'edited-field', None, 'Pinned G4R receipt digest differs'),
    ('R-N10', 'same-governance-bytes-wrong-commit', None, 'Pinned G4R receipt digest differs'),
    ('R-N11', 'owner-quotation', R1N, 'Recovery owner record digest/CR mismatch'),
    ('R-N11', 'embedded-cr', R1N, 'Recovery owner record digest/CR mismatch'),
    ('R-N12', 'unauthorized-sibling', 'docs/p6/decisions/unapproved-sibling.md', 'Closed worktree inventory: unapproved files'),
    ('R-N12', 'checklist-prefix', M2, 'Checklist ' + M2 + ' worktree/authority old prefix differs'),
    ('R-N13', 'old-junit', OLD_JUNIT, 'Immutable D historical evidence differs'),
    ('R-N13', 'manifest-concealment', OLD_JUNIT, 'Immutable D historical evidence differs'),
    *[('R-N14', 'partial-' + Path(path).stem, path, 'Closed worktree inventory: unapproved files')
      for path in POLICY['recovery_publication_paths']],
    ('R-N14', 'unexpected-evidence', 'docs/p6/validation/runtime-unapproved/extra.txt', 'Closed worktree inventory: unapproved files'),
)
RECOVERY_GIT_PROBES = (
    ('R-N04', 'index-only', 'Index differs from HEAD: ' + M1),
    ('R-N05', 'unstaged-only', 'DECISIONS.md worktree/authority old prefix differs'),
    ('R-N08', 'forged-governance-parent', 'Exact B0R/B1R/candidate ancestry or parent chain differs'),
    ('R-N08', 'wrong-merge-parent', 'Exact B0R/B1R/candidate ancestry or parent chain differs'),
)
PUBLICATION_GIT_PROBES = (
    ('R-N15', 'wrong-IR', 'Publication index exact parent IR differs'),
    ('R-N15', 'extra-member', 'Publication inventory differs: incomplete or extra member'),
)


def probe_identity(path):
    if not path.exists():
        return None
    mode = stat.S_IMODE(path.stat().st_mode)
    return dict(sha256=sha(path.read_bytes()), mode=oct(mode))


def mutate_file(path, data=None, mode=None):
    before = probe_identity(path)
    if data is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    if mode is not None:
        path.chmod(mode)
    after = probe_identity(path)
    require(before != after, 'Probe did not change intended file: ' + str(path))
    return dict(path=str(path), before=before, after=after)


def flip(raw, offset):
    return raw[:offset] + bytes([raw[offset] ^ 1]) + raw[offset + 1:]


def original_mutation(authority, scratch, label, name):
    target = scratch / name
    if label in ('file_mode', 'qa_file_mode'):
        return mutate_file(target, mode=0o755), 'File mode changed: ' + str(target)
    if label == 'retired_policy':
        return mutate_file(target, git(authority, 'show', PREDECESSOR + ':' + name)), 'P6 policy changed'
    if label == 'qa_guard_relaxation':
        raw = target.read_bytes().replace(b"c['operator'] == 'sequence_equals'", b"c['operator'] == 'not_equals'")
        return mutate_file(target, raw), 'Unapproved P5 QA bytes: ' + name
    raw = target.read_bytes() if target.exists() else b''
    boundary = {'migration': 'Application inventory differs', 'extra_source': 'Application inventory differs',
                'governance': 'DECISIONS.md worktree/authority exact append differs',
                'active_pin': 'Approved governance pin/ancestry mismatch',
                'app_extra': 'Approved app hooks differ: ' + name,
                'new_policy': 'P6 policy changed', 'qa_other_function': 'Unapproved P5 QA bytes: ' + name,
                'old_failed_evidence': 'Immutable D historical evidence differs: ' + name,
                'unknown_file': 'Closed worktree inventory: unapproved files',
                'unapproved_evidence_root': 'Closed worktree inventory: unapproved files'}.get(label, 'Protected file changed: ' + name)
    return mutate_file(target, raw + b'\n# unapproved mutation\n'), boundary


def scratch_mutation(authority, scratch, label, variant, name, case_dir, env):
    if label in ('R-N09', 'R-N10'):
        source = Path(env[RECEIPT_ENV])
        if label == 'R-N09':
            env.pop(RECEIPT_ENV)
            return [dict(variable=RECEIPT_ENV, original_sha256=sha(source.read_bytes()), now='unset')]
        receipt = strict_json(source.read_bytes(), 'Probe receipt')
        if variant == 'edited-field':
            receipt['decisions_size_bytes'] += 1
        else:
            require(git(authority, 'show', B1R + ':' + M1) == git(authority, 'show', G4R + ':' + M1),
                    'Same-content wrong-approval test precondition')
            receipt['approval_commit'] = B1R
        path = case_dir / 'changed-receipt.json'
        changed = mutate_file(path, canonical_json(receipt))
        env[RECEIPT_ENV] = str(path)
        return [changed]
    path = scratch / name
    if label == 'R-N03':
        return [mutate_file(path, mode=0o755)]
    if label in ('R-N06', 'R-N07'):
        old = path.read_bytes()
        pins = strict_json(old, 'Probe governance pin')
        if label == 'R-N06':
            data = git(authority, 'show', PUBLISHED + ':' + M3) if variant == 'old-g3' else canonical_json(
                pins | {'approval_commit': B1R})
            return [mutate_file(path, data)]
        data = canonical_json(pins | {'decisions_size_bytes': pins['decisions_size_bytes'] + 1})
        companion = scratch / M4
        raw = companion.read_bytes()
        require(raw.count(sha(old).encode()) == 1, 'Probe companion digest is not unique')
        return [mutate_file(path, data), mutate_file(companion, raw.replace(sha(old).encode(), sha(data).encode(), 1))]
    if label == 'R-N14' or variant == 'unauthorized-sibling':
        raw = Path(env[RECEIPT_ENV]).read_bytes() if name == E_RECEIPT else b'Disposable scope probe\n'
        return [mutate_file(path, raw)]
    original = path.read_bytes()
    if label == 'R-N13':
        changed = original + b'\n'
        edits = [mutate_file(path, changed)]
        if variant == 'manifest-concealment':
            manifest = scratch / (HISTORICAL_ROOTS[0] + 'MANIFEST.sha256')
            previous = f'{sha(original)}  {name}\n'.encode()
            replacement = f'{sha(changed)}  {name}\n'.encode()
            raw = manifest.read_bytes()
            require(raw.count(previous) == 1, 'Probe expected one old JUnit manifest row')
            edits.append(mutate_file(manifest, raw.replace(previous, replacement, 1)))
        return edits
    offsets = {('R-N02', 'literal-append'): OLD_DECISIONS[2] + 1, ('R-N11', 'owner-quotation'): 47528 + len(
        b'\n## Owner authorization receipts\n### CR-P6-004 approval\n')}
    return [mutate_file(path, flip(original, offsets.get((label, variant), 0)))]


def commit_probe(root, tree, parent_commits, subject):
    options = [token for parent in parent_commits for token in ('-p', parent)]
    return git_text(root, '-c', 'user.name=Scope Probe', '-c', 'user.email=scope-probe@example.invalid',
                    '-c', 'commit.gpgSign=false', 'commit-tree', tree, *options, '-m', subject)


def checkout_probe(root, commit):
    git(root, '-c', 'core.hooksPath=/dev/null', 'checkout', '--quiet', '--detach', commit)


def git_mutation(root, label, variant):
    head = git_text(root, 'rev-parse', 'HEAD')
    if label == 'R-N04':
        raw = (root / M1).read_bytes()
        changed = flip(raw, 0)
        blob = git(root, 'hash-object', '-w', '--stdin', data=changed).decode().strip()
        git(root, 'update-index', '--cacheinfo', REGULAR, blob, M1)
        require(git(root, 'show', ':' + M1) == changed and (root / M1).read_bytes() == raw, 'Index-only probe was not isolated')
        return [dict(path=M1, before=sha(raw), index_sha256=sha(changed), index_blob=blob, worktree_unchanged=True)]
    if label == 'R-N05':
        index = git(root, 'show', ':' + M1)
        edited = mutate_file(root / M1, flip(index, 0))
        require(git(root, 'show', ':' + M1) == index, 'Unstaged probe changed the index')
        return [edited]
    merge_parents = [G4R, TESTED]
    if variant == 'forged-governance-parent':
        forged_g4r = commit_probe(root, tree_hash(root, G4R), [G3], 'Probe same governance bytes on wrong parent')
        merge_parents = [forged_g4r, PUBLISHED]
    forged_merge = commit_probe(root, tree_hash(root, B0R), merge_parents, 'Probe forged merge parents')
    forged_repin = commit_probe(root, tree_hash(root, B1R), [forged_merge], 'Probe repin descendant')
    altered = commit_probe(root, tree_hash(root, head), [forged_repin], 'Probe candidate on forged history')
    checkout_probe(root, altered)
    require(parents(root, forged_merge) == merge_parents and tree_hash(root, altered) == tree_hash(root, head),
            'Wrong-parent probe did not create its intended Git history')
    return [dict(original_commit=head, mutated_commit=altered, mutated_merge=forged_merge, mutated_merge_parents=merge_parents)]


def publication_mutation(root, variant):
    candidate = git_text(root, 'rev-parse', 'HEAD')
    tree = tree_hash(root, candidate)
    parent = candidate
    receipt_raw = Path(os.environ[RECEIPT_ENV]).read_bytes()
    if variant == 'wrong-IR':
        parent = commit_probe(root, tree, [B1R], 'Probe alternate parent with identical candidate tree')
        checkout_probe(root, parent)
    additions = {E_RECEIPT: receipt_raw, E_REPORT: b'Disposable publication mutation report\n',
                 E_REVIEW: b'Disposable publication mutation review\n',
                 E_INDEX: canonical_json(dict(format='CR_P6_004_EVIDENCE_INDEX_V1', tested_commit=candidate, tested_tree=tree,
                     cr_sha256=POLICY['recovery_cr_sha256'], g4r_receipt_sha256=sha(receipt_raw), artifacts=[]))}
    additions[E_MANIFEST] = ''.join(f'{sha(data)}  {name}\n' for name, data in sorted(additions.items())).encode()
    if variant == 'extra-member':
        additions[PUBLICATION_ROOT + 'unapproved.txt'] = b'Disposable extra member\n'
    changes = [mutate_file(root / name, raw) for name, raw in additions.items()]
    git(root, 'add', '--', *additions)
    commit = commit_probe(root, git_text(root, 'write-tree'), [parent], 'Probe defective publication')
    checkout_probe(root, commit)
    require(parents(root, commit) == [parent] and tree_entries(root, commit).keys() - tree_entries(root, parent).keys() == additions.keys(),
            'Publication mutation did not create its intended Git changes')
    return [dict(original_candidate=candidate, publication_commit=commit, actual_parent=parent), *changes]


def extract_probe(archive, target):
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(target, filter='data')


def execute_probe(label, variant, root, authority, case_dir, env, edits, boundary=None):
    command = [sys.executable, '-B', str(Path(__file__).resolve()), '--probe-audit', str(root), str(authority)]
    started = datetime.now(timezone.utc).isoformat()
    run = subprocess.run(command, cwd=case_dir, env=env, capture_output=True, check=False, timeout=120)
    ended = datetime.now(timezone.utc).isoformat()
    (case_dir / 'stdout').write_bytes(run.stdout)
    (case_dir / 'stderr').write_bytes(run.stderr)
    outcome = dict(probe=label, subcase=variant, argv=command, cwd=str(case_dir), started_utc=started,
                   ended_utc=ended, exit_code=run.returncode, changes=edits,
                   stdout=run.stdout.decode(errors='replace'), stderr=run.stderr.decode(errors='replace'))
    try:
        output = json.loads(run.stdout)
        if boundary is None:
            require(run.returncode == 0 and not run.stderr and output.get('result') == 'PASS', 'Clean control failed: ' + label)
        else:
            reason = output.get('reason', '')
            require(run.returncode == 1 and not run.stderr and output.get('result') == 'REJECTED' and boundary in reason,
                    f'Wrong probe outcome: {label}/{variant}, expected {boundary!r}, observed {reason!r}')
            outcome.update(result='REJECTED', reason=reason, oracle=boundary)
    finally:
        (case_dir / 'result.json').write_bytes(canonical_json(outcome))
    return outcome


def negative_probes(root, directory):
    root, directory = Path(root).resolve(), Path(directory).resolve()
    require(not directory.is_relative_to(root), 'Scope probes must be outside the trusted checkout')
    directory.mkdir(parents=True, exist_ok=True)
    archive = git(root, 'archive', 'HEAD')
    candidate = git_text(root, 'rev-parse', 'HEAD')
    env = os.environ.copy()
    env[RECEIPT_ENV] = str(Path(env[RECEIPT_ENV]).resolve())
    results = []

    def case(name):
        home = directory / name
        home.mkdir()
        return home, home / 'worktree'

    def control(name, real=False):
        home, scratch = case(name)
        if real:
            clone(scratch)
        else:
            extract_probe(archive, scratch)
        try:
            execute_probe(name, 'clean', scratch, scratch if real else root, home, env, [])
        finally:
            shutil.rmtree(scratch)

    def clone(scratch):
        git(root, 'clone', '--quiet', '--no-local', '--no-checkout', '--no-tags', str(root), str(scratch))
        checkout_probe(scratch, candidate)

    control('original-before')
    for label, path in ORIGINAL_PROBES:
        home, scratch = case(label)
        extract_probe(archive, scratch)
        try:
            edit, boundary = original_mutation(root, scratch, label, path)
            results.append(execute_probe(label, 'original', scratch, root, home, env, [edit], boundary))
        finally:
            shutil.rmtree(scratch)
    control('recovery-scratch-before')
    for label, variant, path, boundary in RECOVERY_SCRATCH_PROBES:
        home, scratch = case(label + '-' + variant)
        extract_probe(archive, scratch)
        try:
            probe_env = env.copy()
            edits = scratch_mutation(root, scratch, label, variant, path, home, probe_env)
            results.append(execute_probe(label, variant, scratch, root, home, probe_env, edits, boundary))
        finally:
            shutil.rmtree(scratch)
    for group, definitions, mutate in (('git', RECOVERY_GIT_PROBES, git_mutation),
                                       ('publication', PUBLICATION_GIT_PROBES, publication_mutation)):
        control(group + '-before', real=True)
        for label, variant, boundary in definitions:
            home, scratch = case(label + '-' + variant)
            clone(scratch)
            try:
                edits = mutate(scratch, variant) if group == 'publication' else mutate(scratch, label, variant)
                results.append(execute_probe(label, variant, scratch, scratch, home, env, edits, boundary))
            finally:
                shutil.rmtree(scratch)
    control('after')
    require(git_text(root, 'rev-parse', 'HEAD') == candidate, 'Trusted Git authority moved during probes')
    return results


if __name__ == '__main__':
    if len(sys.argv) != 4 or sys.argv[1] != '--probe-audit':
        raise SystemExit('Usage: scope_audit.py --probe-audit ROOT AUTHORITY_ROOT')
    try:
        print(json.dumps(audit(sys.argv[2], authority_root=sys.argv[3]), sort_keys=True))
    except AuditViolation as exc:
        print(json.dumps({'result': 'REJECTED', 'reason': str(exc)}, sort_keys=True))
        raise SystemExit(1) from None
