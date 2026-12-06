# measure-asr-wer

## Goal

A WER number for a speech recogniser on our audio, comparable before and after a change.

## Steps

1. Collect 20+ held-out clips with correct transcripts (ref<TAB>path or ref<TAB>hyp after transcription).
2. Transcribe with the model under test (whisper-cli, faster-whisper, an API).
3. `python3 code/wer.py --pairs pairs.tsv` for the corpus WER.
4. Repeat for the fine-tuned model; keep both numbers in the project note.

## Edge cases

- Roman Urdu has no standard spelling: normalise both sides (or use CER) before comparing.
- Numbers: normalise '42' vs 'forty two'.

## Don'ts

- Don't compare WER across different normalisation rules.
