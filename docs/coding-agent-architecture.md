# DeskBison repository tools and approvals

Start with the [read-only agent project](agent-platform-architecture.md). It lets you inspect the tool input, result and trace before deciding whether to permit file changes or tests.

## How a request reaches a tool

The provider proposes a `tool_call` or returns a `final` answer. For a call, the harness looks up the registered tool and checks its arguments, capabilities, approval policy and remaining budget. The provider receives the observation on the next step. A denied or failed operation can therefore be followed by another proposal or a final answer.

| Tool | Required capability | Arguments | Approval |
| --- | --- | --- | --- |
| `repo.list_files` | `workspace.read` | Optional `pattern` and `max_entries` | Read-only |
| `repo.read_file` | `workspace.read` | `path` and optional `max_bytes` | Read-only |
| `repo.search` | `workspace.read` | Regex `pattern` and optional `include` and `max_matches` | Read-only |
| `repo.apply_patch` | `workspace.write` | `path`, `expected_sha256` and `replacement_text` | Required for each write |
| `repo.run_tests` | `process.test` | Optional `profile` and `timeout_seconds` | Required for each test run |

Names must appear in the manifest's `enabled_tools` list. The corresponding permissions must appear in `capabilities`. Unknown arguments fail validation. The default `approval_mode: read_only` denies effects even if the tool is listed.

## Inspect a file before editing

In the [example action array](../configs/agent-actions.json), replace the first object with the following call. Keep the final action. This reads the project's own manifest from the `configs/` workspace.

```json
{
  "schema_version": 1,
  "type": "tool_call",
  "name": "repo.read_file",
  "arguments": { "path": "project-example.yaml", "max_bytes": 2048 }
}
```

Check `output.text`, `output.truncated`, `output.size_bytes` and `output.sha256`. A bounded read may show only the beginning of a file. The SHA-256 digest covers the entire original file. Review the complete content before proposing a replacement.

Paths are relative to the workspace. The default policy skips ignored files and sensitive locations such as `.env` files, `.git/`, `models/`, `runs/` and trace directories. Leave `workspace.read_sensitive` disabled for ordinary work. It lifts these exclusions. Scans can also stop at a resource limit. Check `truncated` on listings and `skipped_files` on searches before interpreting an empty result.

## Review an edit or test run

In a separate trusted project, enable only the effects you intend to review. For a project that needs both edits and tests, replace the corresponding fields in the example manifest with this block.

```yaml
enabled_tools:
  - repo.list_files
  - repo.read_file
  - repo.search
  - repo.apply_patch
  - repo.run_tests
capabilities:
  - workspace.read
  - workspace.write
  - process.test
approval_mode: interactive
```

Interactive approval lets the operator accept or decline a specific action. A provider cannot approve its own request. Decline a write if you cannot review its full contents or if another change is in progress.

### Replace one file

Despite its name, `repo.apply_patch` accepts the **complete UTF-8 replacement text** for one file. For an existing file, supply its latest `sha256` as `expected_sha256`. A mismatch fails the operation. Read the file again and reconcile the changes before retrying.

For a new file, the expected hash must be JSON `null`. The following object proposes creating one small file in a disposable workspace.

```json
{
  "schema_version": 1,
  "type": "tool_call",
  "name": "repo.apply_patch",
  "arguments": {
    "path": "example.txt",
    "expected_sha256": null,
    "replacement_text": "DeskBison example\n"
  }
}
```

After approval, DeskBison checks the current file, writes a temporary file beside the target and replaces the target atomically. Inspect `created`, `path` and the returned `sha256`. Review the actual diff before keeping the change.

### Run the fixed test profile

```json
{
  "schema_version": 1,
  "type": "tool_call",
  "name": "repo.run_tests",
  "arguments": { "profile": "pytest", "timeout_seconds": 60 }
}
```

The only profile runs the active Python interpreter with `-m pytest -q -s` in the workspace root. Install the project's test dependencies in that environment first. The tool accepts no shell command or extra flags.

Inspect the observation and the nested result separately. A successful tool invocation can return `output.status: failed` when pytest finds a failing test. Check the return code, output and truncation flag. A timeout or cancellation also needs review before a retry.

## Understand the execution boundary

DeskBison runs trusted callables in worker processes with deadlines, cancellation and output limits. Windows Job Objects can limit a process tree's memory. POSIX process groups support termination, and address-space limits apply per process where available. The same memory setting can behave differently across platforms.

Repository tests execute code with the operating system access of the account running them. They may read files or use the network outside the tool interface. Use a separate OS or container sandbox for untrusted code. An approval prompt, a fixed pytest command and a redacted trace do not provide that isolation.

## Evaluate a coding model

Test on held-out repositories with known fixes. Record whether the model found the relevant file, preserved unrelated changes, handled a stale hash, respected denials, interpreted a failing test and repaired the defect. Compare the accepted diff and test results with the original task. Replay can verify the sequence of decisions while the tests establish the behavior of the change.

For model selection and data preparation, see [training and evaluation](training.md) and [the C infilling exercise](c-tiny.md). These papers inform the design and evaluation criteria.

- [SWE-agent](https://arxiv.org/abs/2405.15793) studies interfaces for navigating, editing and testing repositories.
- [LiveCodeBench](https://arxiv.org/abs/2403.07974) covers execution, repair and test-output prediction.
- [Fill-in-the-middle training](https://arxiv.org/abs/2207.14255) explains how to train on missing spans.
- [StarCoder2 and The Stack v2](https://arxiv.org/abs/2402.19173) discuss data provenance and code training.
- [Qwen2.5-Coder](https://arxiv.org/abs/2409.12186), [DeepSeek-Coder](https://arxiv.org/abs/2401.14196) and [DeepSeek-Coder-V2](https://arxiv.org/abs/2406.11931) describe code-model training at scale.

The [architecture overview](architecture.md) maps these tools to the implementation. The [roadmap](roadmap.md) tracks real-model repair quality and sandbox validation.
