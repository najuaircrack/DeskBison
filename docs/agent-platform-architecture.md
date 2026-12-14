# Run a DeskBison agent project

A project is a YAML file that selects a workspace, a provider, tools and limits. The provider proposes actions. DeskBison checks each tool call against the project policy and records what happened. Start with the supplied manual project to see the whole loop without downloading a model.

## List files and replay the run

After [installing DeskBison](../README.md#quickstart), run this from the repository root.

```sh
deskbison agent-run --project configs/project-example.yaml --request "List up to eight YAML files" --actions configs/agent-actions.json
```

The [project](../configs/project-example.yaml) sets `workspace_root: .`. DeskBison resolves it from the directory containing the manifest, so the file listing covers `configs/`. The command reads [these actions](../configs/agent-actions.json) from a JSON array.

```json
[
  {
    "schema_version": 1,
    "type": "tool_call",
    "name": "repo.list_files",
    "arguments": { "pattern": "*.yaml", "max_entries": 8 }
  },
  {
    "schema_version": 1,
    "type": "final",
    "content": "See the file listing in the first observation."
  }
]
```

The first action runs a real tool. The second returns a fixed message. Changing the request alone leaves the scripted actions unchanged.

1. Check `observations[0].status` for `ok` and look in `observations[0].output.files` for up to eight paths. A run can reach `completed` even if a tool was denied.
2. Save `run_id` and `trace_path`. The latter is relative to the workspace. For this example, prefix it with `configs/` when replaying from the repository root.
3. Replace `RUN_ID` with the returned ID and run the replay command.

```sh
deskbison agent-replay --trace configs/.deskbison/traces/RUN_ID.json
```

A complete run should report `trace_complete: true` and `side_effects_applied: false`. Replay reconstructs recorded events without listing files again, applying edits or rerunning tests. It cannot tell you whether the workspace has changed since the original run.

## Use the same project in Studio or the terminal

Install the `serve` extra for [Studio](../web/README.md) or `tui` for the terminal. Start one interface at a time from the repository root.

```sh
deskbison web --no-browser
```

Open [Studio on localhost](http://127.0.0.1:7860) and select **Agent**. Choose `configs/project-example.yaml` and click **Load project**. Check that the project is `local-workspace` with `read_only` approval. Enter the request in **Agent request**, paste the array above into **Manual action sequence (JSON)** and click **Start agent**. After the run finishes, choose **Replay trace** to inspect its recorded decisions.

```sh
deskbison tui --project configs/project-example.yaml
```

The terminal interface shows the selected project, proposed actions, observations and remaining budgets. Use the same manual actions to compare the result across interfaces.

## Create a project for your workspace

Copy the example manifest to the root of your own project. Keep `workspace_root: .` or select an existing subdirectory. Absolute paths, parent traversal and symlinks that resolve outside the manifest directory are rejected. Versions 1 and 2 of the project manifest are supported. Actions use a separate schema version.

| `provider_kind` | Input | What to expect |
| --- | --- | --- |
| `manual` | A JSON array of actions, no `model` block | Repeats the supplied steps. The CLI limits the action file to 1 MiB. |
| `native` | `model.source` pointing to a local DeskBison checkpoint | Loads the checkpoint and its tokenizer. The model must generate a valid action. |
| `imported` | `model.source` for a compatible external model | Requires the matching runtime, tokenizer and chat format. Network loading is opt-in through `model.allow_network`. |

Local model sources resolve from the **workspace root**. For a native run, keep the tokenizer path stored in the checkpoint relative to that workspace too. For example, after the [CPU quickstart](../README.md#train-and-evaluate-a-tiny-model), a manifest placed at the repository root can replace its `provider_kind` line with this block.

```yaml
provider_kind: native
model:
  source: runs/public-smoke/run/last.pt
  device: cpu
  chat_format: auto
  max_new_tokens: 128
```

Omit `--actions` for model providers. The tiny checkpoint exercises loading and generation. In the CPU example it returned invalid JSON, so the harness reported `blocked` without calling a tool. For coding work, evaluate a compatible licensed model on held-out tasks before enabling writes. Some imported models require an explicit chat format. Check the model's template and tokenizer before changing the prompt.

## Control what the agent can do

The example grants only `workspace.read` and enables three inspection tools. Selecting another provider grants no new permissions. See [repository tools and approvals](coding-agent-architecture.md) before allowing tests or writes.

| Run limit | Default | Example |
| --- | ---: | ---: |
| `max_steps` | 12 | 12 |
| `max_tool_calls` | 12 | 12 |
| `max_wall_seconds` | 120 | 120 |
| `max_tokens` | 4,096 | 8,192 |
| `max_context_bytes` | 262,144 | 262,144 |
| `max_output_bytes` | 65,536 | 65,536 |

Token accounting can use conservative byte counts and includes prompt overhead. A short request can exhaust the budget when it includes tool schemas, context and earlier observations. Narrow the file scan or reduce the context before raising limits. Use `resources.context_paths` to select specific files. DeskBison records each file's path, hash, size and truncation status with the context.

## Keep traces private

The harness writes checksummed traces to `.deskbison/traces/` inside the workspace by default. Even a read-only project needs permission to write its trace. Persisted events redact payloads and argument values by default. The live result can still contain file names, source text and tool output. Review it before sharing.

Keep traces out of source control and remove local copies when you no longer need them for replay. The [migration guide](migration.md) covers older trace locations. See the [roadmap](roadmap.md) for open work on model quality, memory governance and isolation.
