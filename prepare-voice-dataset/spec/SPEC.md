# prepare-voice-dataset

## Goal

A consented LJSpeech-style dataset (metadata.csv + wavs/) that passes every check, with its total minutes known.

## Steps

1. Record or collect clean speech of one speaker (quiet room, same mic) with written consent saved as consent.txt.
2. Split into 1-15 s clips (silence-based); transcribe (whisper-cli) and correct by hand.
3. Write metadata.csv as id|text|normalized text (numbers as words).
4. Resample: `ffmpeg -i in.wav -ar 22050 -ac 1 -sample_fmt s16 wavs/<id>.wav`.
5. `python3 code/check_voice_dataset.py dataset --min-minutes 20` until 0 problems.

## Edge cases

- Piper fine-tunes work from about 20-30 minutes; less gives a rough voice.
- Background music or two speakers in a clip ruins training: drop the clip.

## Don'ts

- Don't use a voice without the speaker's consent.
- Don't commit real voice data to git.
