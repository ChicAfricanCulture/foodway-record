"""Check that builder.html produces valid Foodway Record 0.6 files.

Usage:
    uv run --with jsonschema python3 tools/test_builder.py

Requires Node.js. No network or browser is needed.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NODE = r"""
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const html = fs.readFileSync(process.argv[1], 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length, 1, 'Expected one inline script');
const context = {module: {exports: {}}, console};
vm.createContext(context);
vm.runInContext(scripts[0][1], context);
const b = context.module.exports;
const out = {};
function save(name, state) {
  const result = b.build(state);
  assert.equal(result.errors.length, 0, name + ': ' + result.errors.join('; '));
  out[name] = result.record;
  return result.record;
}
save('kampala', b.fromRecord(b.SAMPLES.kampala));
save('starter', b.fromRecord(b.SAMPLES.starter));

const s = b.blank();
s.name = 'Household beans';
s.kind = 'practice';
s.settings = ['household', 'community'];
s.place = b.fact();
s.place.value = 'Home';
s.sources[0].citation = 'Illustrative recorder';
s.sources.push({id:'source2', citation:'Illustrative second source', url:'', type:'oral', extra:{}});
s.lineage[0].person.value = 'Mary';
s.lineage[0].relation = 'grandmother';
s.lineage[0].generation.value = '0';
s.people.push({id:'person1', name:'Mary', other:'Mary Jones\nNana', relation:'grandmother', note:'', extra:{}});
s.lineage[0].personRef = 'person1';
s.steps[0].text = 'Soak the beans.';
s.steps[0].written = '2 cups';
s.steps[0].original.value = 'Two handfuls';
const second = b.newStep();
second.text = 'Cook until soft.';
second.different = true;
second.lineage[0].person.value = 'Older children';
second.lineage[0].relation = 'kitchen group';
second.lineage[0].learnedBy = 'peer';
second.cue.value = 'The beans split';
s.steps.push(second);
const v = b.newVoice();
v.speaker.missing = true;
v.speaker.kind = 'withheld';
v.speaker.reason = 'Protect the child';
v.quote.value = 'At home we added greens.';
v.quote.sources = ['source2'];
v.step = second.key;
s.voices.push(v);
const c = b.newComparison();
c.baseline = 'Neighboring household';
c.comparison.missing = true;
c.comparison.kind = 'not_asked';
s.comparisons.push(c);
s.consent.permission = 'public_anonymous';
s.consent.date = '2026-12-26';
for (const text of ['Comfort', 'A daily rule']) {
  const f = b.fact(); f.value = text; s.authorship['ea:communalMeaning'].push(f);
}
const sense = b.newSense();
sense.notice.value = 'Smoky';
s.senses['ea:smell'].push(sense);
save('all sections', s);

for (const kind of ['not_asked','not_recorded','not_found','lost','withheld','not_applicable','prohibited','not_known_here']) {
  const t = b.blank();
  t.name = 'Absence test';
  t.sources[0].citation = 'Illustrative recorder';
  t.place.missing = true;
  t.place.kind = kind;
  const r = save('absence ' + kind, t);
  assert.equal(r['ea:place']['ea:value'], null);
  assert.equal(r['ea:place']['ea:absence']['ea:absenceKind'], kind);
}
assert(b.build(b.blank()).errors.length > 0, 'An empty form must not be downloadable');
const bad = b.fromRecord(b.SAMPLES.starter);
bad.lineage[0].generation.value = '-1';
assert(b.build(bad).errors.length > 0, 'Negative generations must fail');

// Loading the embedded samples must preserve all of their information.
for (const [key, name] of [['kampala','kampala'], ['starter','starter']]) {
  const original = b.SAMPLES[key];
  const generated = out[name];
  for (const k of Object.keys(original)) {
    assert(k in generated, name + ' lost ' + k);
  }
}
process.stdout.write(JSON.stringify(out));
"""


def main():
    result = subprocess.run(
        ["node", "-e", NODE, str(ROOT / "builder.html")],
        capture_output=True, text=True
    )
    if result.returncode:
        print(result.stderr, file=sys.stderr)
        return 1
    records = json.loads(result.stdout)
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for i, (name, record) in enumerate(records.items()):
            path = Path(tmp) / f"{i:02d}.foodway.jsonld"
            path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
            paths.append(str(path))
            print(f"Testing {name}: {path.name}")
        return subprocess.run(
            [sys.executable, str(ROOT / "tools" / "validate.py"), *paths]
        ).returncode


if __name__ == "__main__":
    sys.exit(main())
