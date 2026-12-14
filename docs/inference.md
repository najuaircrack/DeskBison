# Generate, export and serve a local model

Use the checkpoint from the [CPU quickstart](../README.md#train-and-evaluate-a-tiny-model). Run these commands from the repository root with the same Python environment. Keep the checkpoint, its metadata and any separate tokenizer together. Only load files from sources you trust.

## Generate one completion

```sh
deskbison generate --checkpoint runs/public-smoke/run/last.pt --device cpu --prompt "int add" --deterministic --max-new-tokens 16
```

`generate` prints the continuation and exits. Use [`chat`](cli.md#chat) for an interactive conversation. The three-step checkpoint has a 64-token context and a byte tokenizer. Expect an incoherent continuation. A fixed prompt and deterministic decoding make it easier to compare the same model across formats.

## Export and reload

Choose a fresh destination for each export. Start with the full-precision GGUF path to check a round trip through the DeskBison loader.

```sh
deskbison export --checkpoint runs/public-smoke/run/last.pt --format gguf --dtype f32 --out exports/public-smoke.gguf
deskbison generate --model exports/public-smoke.gguf --device cpu --prompt "int add" --deterministic --max-new-tokens 16
```

DeskBison stores a custom architecture and tokenizer in the GGUF container. The native loader reads it directly. Other GGUF runtimes need a model architecture they support. The `f16` option reduces weight precision and can change the output.

For ONNX, install the export extra and keep `public-smoke.onnx.deskbison.json` beside the graph. That sidecar carries the tokenizer, configuration and context length.

```sh
python -m pip install -e ".[export]"
deskbison export --checkpoint runs/public-smoke/run/last.pt --format onnx --out exports/public-smoke.onnx
deskbison generate --model exports/public-smoke.onnx --device cpu --prompt "int add" --deterministic --max-new-tokens 16
```

On the [verified example](../GATES.md), the checkpoint, full-precision GGUF and ONNX exports produced the same 16-token deterministic continuation. For the native tokenizer, the beginning-of-sequence token counts toward the ONNX context limit. The current ONNX path supports dense manual or SDPA attention and CPU inference. Test the intended prompt lengths and compare logits as well as generated text. A matching short sample alone cannot establish equivalence across inputs.

### Give an imported model a name

```sh
deskbison import --model exports/public-smoke.gguf --name smoke-local
deskbison generate --model smoke-local --device cpu --prompt "int add" --deterministic --max-new-tokens 16
```

The registry defaults to `models/imports.json`. Registration records the source and backend. Keep the model at its original path and use the same working directory for relative sources. An existing name requires an explicit `--replace`. Use `DESKBISON_MODEL_REGISTRY` to select a separate registry.

For a compatible local Transformers directory, install the `pretrained` extra and point `--model` at the directory containing the configuration, weights and tokenizer. For a compatible external llama.cpp model, install the `gguf` extra. Network loading requires explicit opt-in. Check the model's license, tokenizer and chat template before use.

## Send a request to the local API

The `serve` extra from the quickstart provides the inference server. Start it in one terminal and leave it running. [Studio](../web/README.md) is a separate application on port 7860.

```sh
deskbison serve --checkpoint runs/public-smoke/run/last.pt --device cpu --host 127.0.0.1 --port 8000
```

Run this Python example in a second terminal. It uses only the standard library and sends the prompt to the local server.

```python
import json
import os
from urllib.request import Request, urlopen

url = "http://127.0.0.1:8000/v1/completions"
body = {"model": "deskbison", "prompt": "int add", "max_tokens": 16, "mode": "deterministic"}
headers = {"Content-Type": "application/json"}
key = os.environ.get("DESKBISON_API_KEY", os.environ.get("LATTICEKIN_API_KEY"))
if key:
    headers["Authorization"] = f"Bearer {key}"

request = Request(url, data=json.dumps(body).encode(), headers=headers)
with urlopen(request, timeout=30) as response:
    result = json.load(response)
print(repr(result["choices"][0]["text"]))
print(result["usage"], result["usage_measurement"])
```

| Endpoint | What to check |
| --- | --- |
| `GET /health` | The server reports `ok` and uptime. |
| `GET /v1/models` | Read the served model ID before sending a request. |
| `POST /v1/completions` | Supply `prompt` and read `choices[0].text`. |
| `POST /v1/chat/completions` | Supply `messages` with roles and content. Read `choices[0].message.content`. |
| `GET /metrics` | Inspect request and token counters, uptime and active requests. |

For streaming, set `stream` to `true` and parse server-sent events through `[DONE]`. Check for error events before accepting a partial answer. Usage can be measured by retokenizing visible text. Read `usage_measurement` when comparing counts.

Stop the server with Ctrl+C. Keep it on loopback. When an API key is configured, both terminals need the same value. Keep keys out of prompts, logs and source control. See [serving options](cli.md#serve) and [deployment limits](roadmap.md) before considering shared access.
