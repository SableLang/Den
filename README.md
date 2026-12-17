# Den

An IDE for [Sable](https://github.com/Rikarin/Sable), shaped like Xcode and
written in Sable: [Anbu](https://github.com/SableLang/Anbu) is its UI toolkit
and [Platform](https://github.com/SableLang/Platform) the window under it.

```bash
sable run --release
```

Run it optimised: a dev build lays out and records slowly. A build from
nothing takes several minutes, as the Anbu it is pinned to is compiled whole
with the program.

## Status

The window, its parts and the commands between them are there, and a program
can be written, run and debugged; what is missing is in the table.

| Part | Works | Not built yet |
|---|---|---|
| Toolbar | Run, Debug, Stop, the scheme (chosen, edited, added), the project and its branch, the activity view, issue counts | choosing a destination |
| Navigators | Project (tree, filter), Find, Issues, Tests (by module and case, run one or the failed, results as they come), Debug (gauges, threads, the stack), Breakpoints, Reports (each run's output kept) | Source Control, Bookmarks, dependencies and a workspace's members |
| Editor | tabs, jump bar, highlighting, minimap, find and replace, issues underlined as they are typed, completion, ⌘-click to a definition, uses, rename, format, format on save, code actions, Quick Help on hover, a call's parameters as it is typed | split editors, a test's mark in the gutter, coverage in the gutter |
| Debug area | variables, watches, the console with a filter, and the debugger's bar | a terminal for the program |
| Debugger | see [below](#debugging); seen on macOS only | stopping where an error is thrown, async callers, breakpoints for one thread, Linux and Windows |
| Inspectors | File, Quick Help (an issue's code explained) | History, Quick Help for the name at the caret |
| Product | Build, Run, Debug, Test (with coverage), Analyze, Clean, Stop, Fix All, Format Project, under the scheme chosen, through the `sable` command; New Package and New Package Here | adding and updating dependencies, searching the registry, toolchains |
| Open Quickly, Quick Actions | files and symbols by name; every command; any `sable …` typed, run in the console | |

What the editor knows of Sable comes from the toolchain's own language server,
`sable lsp`, which Den starts with a package and tells of every edit. It checks
the whole package first, which takes some seconds: the bar under the editor
says so, and what was asked meanwhile is answered then. Definitions in a
dependency or the standard library open too, read-only. Other languages have
colours and no more.

What other programs do to the project is followed as it happens: a file open and
unchanged is read again, one with unsaved changes is asked about, one removed
stays open as not saved, and the navigator, the branch and the language server
keep up. A file from outside the project is looked at again when Den's window
is come back to.

What Den knows of the package — its members, programs, tests and
dependencies — is what `sable tree --json` says, asked again when a manifest
or `sable.lock` changes. A scheme is a program with its profile, features,
arguments, environment and folder; they are kept for each project, outside
it, with the breakpoints. Den finds `sable` in `SABLE`, else in
`~/.sable/bin`, else on the path, and says how to install it where none is.

Run builds the scheme's program, then starts it under the system's `script`,
so that its output comes as it is written and the line typed under the console
is its input ([SableLang/Den#54](https://github.com/SableLang/Den/issues/54));
a terminal of its own needs a pseudo-terminal from Platform
([SableLang/Platform#115](https://github.com/SableLang/Platform/issues/115)).
On Windows its output comes when it ends. One that is debugged reads the lines
typed under the console too.
On macOS the menus are in the system's menu bar and the toolbar is the window's
title bar; elsewhere the menus are in the window.

## Debugging

Den debugs through LLVM's `lldb-dap`, which comes with Xcode and its command
line tools; `LLDB_DAP` names another. Debug builds the program with its debug
information and starts it; a click beside a line's number, or `⌘\`, puts a
breakpoint there.

- A breakpoint may have a condition, a hit count, a message to say in place of
  stopping, and another it waits for. They are kept for each project, outside
  it, with the watches and the schemes.
- Stopped, the line and why are shown in the editor with what its names hold.
  The variables can be opened and set; the console evaluates, and takes lldb's
  own commands after `lldb`.
- A trap stops at the program's own line, with its message.
- Also in the Debug menu: one test, a running process, a core dump, running to
  the caret's line, stepping into one call of a line, the disassembly, and a
  variable's memory.

[SableLang/Den#11](https://github.com/SableLang/Den/issues/11) has what is
left, and what has not been tried.

## Options

```bash
sable run --release -- ~/Projects/SableLang/Anbu --theme light
```

- `<folder>`: the project to open (the working directory by default).
- `--open <file>`: a file to open, at a place where one follows it
  (`src/lib.sb:3:12`).
- `--theme dark|light|system`: the appearance (dark by default).
- `--navigator <name>`: the navigator to open on (`project`, `find`, `issues`, …).
- `--do <commands>`: what to do once the window is open, with commas between,
  each as soon as it can be: a command by its id in
  `src/Den/DenApp+Commands.sb` or `DenApp+Debug.sb` (`build`, `debug`,
  `stepOver`, …), `>text` to choose in the palette one opened, and `=text` or
  `<text` to type a line under the console where the program is stopped, or
  while it runs.
- `--ui <folder>`: where Den's own view is read from.
- `--ui-renderer gpu|software`, `--ui-size WxH`, and `--ui-capture <folder>`
  with `--ui-frames N`, which writes the last frame as `frame.png` with no
  window shown: Platform's.

## The modules

| Module | Tier | What it is |
|---|---|---|
| `Den.Toolchain` | core | running `sable` and the programs it builds, and reading what it says: commands, runs, issues, tests, coverage, fixes, and its language server |
| `Den.Workspace` | core | the project on disk: files, kinds, the package as the toolchain describes it, schemes, what is kept of it, searching |
| `Den` | extension | the application: the stores and the window's wiring |

A core module knows nothing of a window, so it is tested without one. The
view is markup and stylesheets under `ui/`, read when the window opens and
again whenever one is saved: edit them while Den runs.
[CONTRIBUTING.md](CONTRIBUTING.md) has the layout of both.
