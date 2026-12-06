<!-- lp:generated:start -->
# Voice models (public packs): pack index

Space `voice-models-public` · category ai-training · visibility public-approved · owner waleed

## ai-training

### measure-asr-wer 0.1.0

Measure speech-to-text accuracy as word error rate: score transcripts against references, with a free local smoke test (macOS say -> whisper-cli -> WER under 0.2).

Goal: A WER number for a speech recogniser on our audio, comparable before and after a change.

- path: `measure-asr-wer/`
- keys: none
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 3/3 via whisper-cli-mac · reliability 7/7

### prepare-voice-dataset 0.1.0

Get a TTS voice dataset ready before training: LJSpeech layout, mono 16-bit at one sample rate, 1-15 s clips, numbers spelled out, total minutes counted and a consent file present.

Goal: A consented LJSpeech-style dataset (metadata.csv + wavs/) that passes every check, with its total minutes known.

- path: `prepare-voice-dataset/`
- keys: none
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via python-stdlib · reliability 7/7
<!-- lp:generated:end -->
