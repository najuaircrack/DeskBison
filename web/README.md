# DeskBison Studio

Studio is the React interface for a local DeskBison workspace. Open **Dashboard** to inspect training metrics, **Agent** to load a project, and **Evaluations** or **Artifacts** to review results. The Python server owns files, model execution, job state and tool approvals.

## Run the packaged interface

Use the [Python quickstart](../README.md#quickstart) with the `serve` extra. Run these commands from the **repository root** with a fresh output path.

```sh
python scripts/run_smoke.py --out runs/public-smoke
deskbison web --run runs/public-smoke/run --no-browser
```

Visit [127.0.0.1:7860](http://127.0.0.1:7860). The CLI uses the current directory as the workspace by default. Use `--workspace` to choose a different root and keep the selected run inside it. Stop the server with Ctrl+C.

To check the operator, choose **Agent**, leave `configs/project-example.yaml` in the manifest field and select **Load project**. Confirm the name `local-workspace` and the `read_only` policy. The [agent walkthrough](../docs/agent-platform-architecture.md) explains how to run the manual example.

## Develop the frontend

Keep the Python server running. In a second terminal, use Node 24 and run the following from the repository root.

```sh
npm ci --prefix web
npm --prefix web run dev
```

Open the local URL printed by Vite. The [development proxy](vite.config.ts) forwards `/api` and `/stream` to the Python server on port 7860. If the interface opens without data, check the backend port, workspace and the response from [the workspace endpoint](http://127.0.0.1:7860/api/workspace).

| Area | Source |
| --- | --- |
| Routes, navigation and server access | [App.tsx](src/App.tsx) |
| Fetch, authentication and job state | [api.ts](src/lib/api.ts), [storage.ts](src/lib/storage.ts) and [useJob.ts](src/lib/useJob.ts) |
| Shared controls and responsive styles | [ui.tsx](src/lib/ui.tsx) and [index.css](src/index.css) |
| Agent workflow | [Operator.tsx](src/pages/Operator.tsx) and [webapp.py](../src/deskbison/webapp.py) |
| Browser identity | [index.html](index.html), [favicon.svg](public/favicon.svg) and [logo guide](../docs/brand.md) |

## Test and package

```sh
npm --prefix web test -- --run
npm --prefix web run lint
npm --prefix web run build
npx --offline scopeway ux check
```

The final command requires the [root development tools](../CONTRIBUTING.md#agent-scopeway). The production build runs TypeScript and Vite, replacing `src/deskbison/web_dist/`. Edit `web/src/` and `web/public/` and rebuild. The Python wheel serves the compiled files without requiring Node at runtime.

Check the packaged app at desktop width and around 390 CSS pixels. Tab through navigation, expand **Server access**, verify its labeled password field and close it again. Try an empty project, a failed load, a successful load and a running job. Inspect the layout while controls are disabled and while results are visible. Keep approval and cancellation actions reachable.

## Workspace privacy

Use public fixtures when recording screenshots or test failures. **Server access** stores a token in session storage for this tab. Apply an empty value to clear it. Treat traces, pasted model output, uploaded data and exported files as private even when the UI summarizes them. Keep the server on loopback. Shared deployments need additional access controls and isolation.
