# Evidence: measure-asr-wer

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check measure-asr-wer`.

## Checks

```yaml
checks:
  - name: wer-pairs
    description: "3 pairs, 2 errors over 10 reference words"
    run: "python3 $LP_PACK_DIR/code/wer.py --pairs $LP_PACK_DIR/outcome/fixtures/pairs.tsv"
    expect_stdout: "WER 0.200"
  - name: wer-threshold
    run: "python3 $LP_PACK_DIR/code/wer.py 'a b c d' 'a x c' --max 0.2"
    expect_exit: 1
  - name: local-whisper-smoke
    description: "macOS say + whisper-cli medium, free"
    run: "bash $LP_PACK_DIR/code/asr_smoke.sh"
    expect_regex: "WER 0\\.(0|1)\\d\\d"
    timeout: 600
rubric:
  - "Output matches spec/SPEC.md Goal."
```

## Version 0.1.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:28:55 | whisper-cli-mac | default | darwin-a8f040c2 | PASS | 13.5 |
| 2026-12-04T18:03:07 | whisper-cli-mac | default | darwin-a8f040c2 | PASS | 20.86 |
| 2026-12-04T18:03:27 | whisper-cli-mac | default | darwin-a8f040c2 | PASS | 20.14 |
| 2026-12-04T18:03:47 | whisper-cli-mac | default | darwin-a8f040c2 | PASS | 19.35 |
| 2026-12-04T18:19:43 | whisper-cli-mac | default | darwin-a8f040c2 | PASS | 10.62 |
| 2026-12-04T18:19:50 | whisper-cli-mac | default | darwin-a8f040c2 | PASS | 6.86 |
| 2026-12-04T18:20:00 | whisper-cli-mac | default | darwin-a8f040c2 | PASS | 9.65 |

## Inputs (fixtures)

- `outcome/fixtures/pairs.tsv`

