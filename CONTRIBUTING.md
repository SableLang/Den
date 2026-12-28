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
| `e2e/` | `den-e2e`, the tests that use Den as a person does: the runner, the driver (`DenDriver.sb`) and what stands in for the person's own things; `e2e/tests/<Area>Tests.sb` holds the tests, and `e2e/commands-not-run.txt` the commands none of them runs yet |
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

```bash
sable check --deny-warnings
```

```bash
sable test --doc
```

The tests and doc examples are the core modules', but the application is
built with them: a first run takes about four minutes and 12 GB, and
`--filter` runs some of them.

```bash
sable fmt
```

To see a change with no window:

```bash
target/release/den --open src/bin/den.sb --ui-capture captures --ui-frames 4
```

`--ui ui` reads the documents and stylesheets from `ui/`, not those compiled
in, so that a change to one shows without a build.

## The end-to-end tests

`den-e2e` starts Den, presses and types in it, and looks at what is shown and
at what is on the disk. It is a program of its own, so that Den does not link
`Anbu.Testing`; it is built with Den, by `sable build` (a first build takes several minutes).

With no window, every test, four at once:

```bash
target/dev/den-e2e
```

Those whose name contains a word (`--list` prints the names):

```bash
target/dev/den-e2e welcome
```

In a real window, one after another, what is about to be used outlined and the
test's pointer drawn on it, each step printed in the terminal:

```bash
target/dev/den-e2e --watch --pace 1000ms welcome
```

While one is watched, ⌃⌥Space pauses and goes on, ⌃⌥→ does one step and ⌃⌥Q
stops. Your own mouse and keys do nothing until it is paused. `--step` waits
before each step, and `--pause-on-failure` leaves the window open, to be used,
where a test failed.

What a failed test saw is kept in `target/e2e/<name>`: the window as
`window.png`, and its elements as `tree.txt`. `--times 10` runs each ten times,
to find one that fails now and then.

**What is the person's is not touched.** Each test runs in a process of its own
with a new folder for its home, so Den's settings, the recent projects and git's
settings are the test's. The clipboard, file dialogs, the browser, the file
manager and the keychain are stand-ins, watched too, and the trash is a folder of
the test's. `sable` is one as well
(`StandInSable`): it answers with what the test told it to
(`den.home.sable("build", says: …)`), as a language server too. Git is the real
one.

**To write one,** add an `EndToEndTest` to its area's file:

```sable
EndToEndTest("welcome.open") { den in
    let folder = den.home.program("app")
    try den.start()
    den.answerDialog(folder)
    try den.click(.button("Open…"))
    try den.wait("the project is open") { den.hasOpen("app") }
}
```

- Find things as a screen reader names them (`.button`, `.field`, `.menuItem`,
  `.text`). Where only a class (`.css`) finds something, give it a name where a
  person would need one too.
- A step waits until it can be done, and `wait` and `expect` until they hold.
  Never wait for a length of time.
- A test of git starts from `TestRepository`: its `run` and `pick` go on once
  git has answered all that Den asked it, and its `expect` asks git itself.
- What the language server answers is written with `ServerSays`, by the words of
  the file it is about: `den.home.server("textDocument/definition", says: …)`.
  A question with no answer given is answered with nothing.
- After a run of every test that passed, each of Den's commands has to have been
  run by one or be in `e2e/commands-not-run.txt`, with why; and one that is run
  now has to be taken out of it.

## Raising Platform or Anbu

Platform's `platform-ui` names the revision of Anbu it is built on, and one
program has one Anbu: raise both in `package.sb` together, to what Platform
names, and `sable-toolchain` to what they compile on.
