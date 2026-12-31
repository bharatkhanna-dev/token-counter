# token-counter

Small Python helpers for counting text tokens with OpenAI's `tiktoken`.
No API key or network request is required by this package.

## Install

```bash
pip install token-counter
```

## Python

```python
from token_counter import count_tokens

print(count_tokens("Hello, world!", model="gpt-4o"))
print(count_tokens("Hello, world!", model="o200k_base"))
print(count_tokens("Hello, world!"))  # defaults to cl100k_base
```

`model` can be a model name recognized by `tiktoken` or a known encoding name.
The count is for text only. Chat message framing, tools, images, and
provider-specific accounting may add tokens. Other providers may use different
tokenizers.

## Command line

```bash
token-counter --model gpt-4o "Summarize this document"
```

## Scope

This project intentionally stays small: accurate local tokenization only. It
does not include hard-coded API pricing because prices and billing rules change.

## Development

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).