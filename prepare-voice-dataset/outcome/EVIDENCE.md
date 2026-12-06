# Evidence: prepare-voice-dataset

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check prepare-voice-dataset`.

## Checks

```yaml
checks:
  - name: voice-dataset-good
    run: "W=$(mktemp -d); python3 $LP_PACK_DIR/code/make_voice_fixture.py $W good >/dev/null && python3 $LP_PACK_DIR/code/check_voice_dataset.py $W"
    expect_regex: "3 clips, 0\\.12 min, 0 problems"
  - name: voice-dataset-bad-caught
    description: "missing consent, wrong rate, too short, digits, missing wav"
    run: "W=$(mktemp -d); python3 $LP_PACK_DIR/code/make_voice_fixture.py $W bad >/dev/null; python3 $LP_PACK_DIR/code/check_voice_dataset.py $W; test $? -eq 1 && echo CAUGHT"
    expect_regex: "consent\\.txt missing[\\s\\S]*digits[\\s\\S]*44100 Hz[\\s\\S]*outside[\\s\\S]*wav missing[\\s\\S]*CAUGHT"
rubric:
  - "Output matches spec/SPEC.md Goal."
```

## Version 0.1.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.43 |
| 2026-12-04T18:03:07 | python-stdlib | default | darwin-a8f040c2 | PASS | 3.4 |
| 2026-12-04T18:03:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 1.07 |
| 2026-12-04T18:03:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 2.96 |
| 2026-12-04T18:19:37 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T18:19:38 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T18:19:38 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.45 |

