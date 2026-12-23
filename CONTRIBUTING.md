# Contributing to Den

## The layout

| Where | What |
|---|---|
| `package.sb` | the manifest: the modules, their tiers, and the revisions of Platform and Anbu |
| `sable-toolchain` | the toolchain version this repository is built with |
| `src/bin/den.sb` | the program: its `main`, and nothing else |
| `src/lib.sb` | the `Den` module's index: its comment, and no declarations |
| `src/Den/<Area>/<Type>.sb` | one file per type of the application, in a folder for each part of it: `App` (the window, its commands and palette), `Editor`, `Navigators`, `SourceControl`, `GitHub`, `Build`, `Debug`, `Testing`, `Notebooks`, `Settings`; an extension of `DenApp` (`DenApp+Debug.sb`) with the part it is for |
| `src/<Module>/<Area>/<Type>.sb` | one file per type of a core module, in a folder for each part of the larger ones (`Den.Toolchain`'s `Build`, `Debugging`, `LanguageServer`, …; `Den.Workspace`'s `Project`, `Packages`, `Settings`); the module's index, named after its last part, at its root |
| `tests/<Module>/<Type>Tests.sb` | one per type, under the module it tests, its module `<Type>Tests` |
| `ui/app.axml` | the shell: the menu bar, and the hosts the other documents are mounted in |
| `ui/toolbar.axml`, `navigator.axml`, `editor.axml`, `debug.axml`, `inspectors.axml`, `palette.axml`, `options.axml` | each part of the window |
| `ui/components/` | components (`@component`) and their `@code`: an inspector, a tab, the rows of the navigators and the palette |
| `icon/` | Den's icon, and the same with the margin the Mac's Dock expects; compiled into the program (`Resources`) |
| `fonts/` | Inter, which the rest of the window is written in, and JetBrains Mono without ligatures, which code is; each with its licence (SIL OFL 1.1); compiled into the program (`Resources`) |
| `ui/theme.acss` | the palette as tokens, light and dark, and the utilities' (`@theme`) |
| `ui/shell.acss` and the rest | what depends on a state; layout is utility classes in the markup |

## The modules

| Module | Tier | What it is |
|---|---|---|
| `Den.Toolchain` | core | running `sable` and the programs it builds, and reading what it says: commands, runs, issues, tests, coverage, fixes, and its language server |
| `Den.Workspace` | core | the project on disk: files, kinds, the package as the toolchain describes it, schemes, what is kept of it, searching, naming and moving files; the settings and their file; snippets |
| `Den.SourceControl` | core | running `git` and reading what it says: the state of the repository, branches, history and its graph, blame, stashes, worktrees, remotes, submodules, the repositories in a folder, a change made into a patch |
| `Den.GitHub` | core | asking GitHub's API, beside the frame loop and with ETags, and reading its answers: a remote's repository, a branch's pull request, runs, jobs and their steps, annotations, a job's log and the errors in it |
| `Den.Http` | core | HTTP requests: reading `.http` files and the environment files, filling in `{{name}}`, sending, and the answers kept, without what is secret; a service's endpoints from OpenAPI, and `curl` commands read and written |
| `Den.Notebook` | core | notebooks: a `.sbnb` file's cells (`// %%`), the program and the package Den runs for one, and reading what SableLang/Notebook's `show` writes: a run's output by cell, its tables paged |
| `Den` | extension | the application: the stores and the window's wiring |

A core module knows nothing of a window, so it is tested without one.

## How the application fits together

`DenApp` makes the stores, mounts the documents and runs the loop. A store
(`WindowLayout`, `Documents`, `Builder`, `IssueList`, `Console`, …) holds
signals and gives the markup a scope (`scope()`), which the documents name
it by: `@build.activity`, `@layout.minimap`. Every command is registered
once in `DenApp+Commands.sb`, with its key; menus, buttons and Quick Actions
run it by its id (`@cmd.build`).

What runs beside the window — a dialog, the toolchain — is awaited by a task
and its answer put in a queue, which the frame loop polls: a store is only
touched on the main thread.

The debugger is in two halves. `DebugSession` (`Den.Toolchain`) is the
session's states and its messages with `lldb-dap`, told what it hears and
tested with no lldb; `DebugAdapter` is the process. `Debugger` (`Den`) owns
both, with what is kept of debugging for the project, and `DenApp+Debug.sb`
has its commands and what the editor shows.

## The commands

Run `sable` by its full path (`~/.sable/bin/sable`): one found on the path
gets another build id, and the two take each other's cache for another
compiler's ([Rikarin/Sable#1410](https://github.com/Rikarin/Sable/issues/1410)).

```bash
sable check --deny-warnings
```

```bash
python3 -I tools/test-core.py
```

That is `sable test --doc` for the core modules alone, which is all the tests
and doc examples are of; on the whole package it builds the application first,
and takes over 20 GB ([#231](https://github.com/SableLang/Den/issues/231)). It
takes the same options (`--filter`, say), and `SABLE` names the command.

```bash
sable fmt
```

To see a change with no window:

```bash
target/release/den --open src/bin/den.sb --ui-capture captures --ui-frames 4
```

`--ui ui` reads the documents and stylesheets from `ui/`, not those compiled
in, so that a change to one shows without a build.

## Raising Platform or Anbu

Platform's `platform-ui` names the revision of Anbu it is built on, and one
program has one Anbu: raise both in `package.sb` together, to what Platform
names, and `sable-toolchain` to what they compile on.
