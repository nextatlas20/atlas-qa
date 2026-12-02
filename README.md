# AtlasQA Toolkit

Data preparation and evaluation code for the AtlasQA multilingual question answering
corpus.

## Release status

✅ Released — the preprocessing pipeline, language-specific tokenizers, and the
official scoring script are public.

## Quick start

```bash
pip install -r requirements.txt
python src/score.py --pred predictions.jsonl --gold dev.jsonl
```
