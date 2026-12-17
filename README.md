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

A skeleton: the window, its parts and the commands between them are there,
and the parts that need a language server or a debugger are not.

| Part | Works | Not built yet |
|---|---|---|
| Toolbar | Run, Stop, the project and its branch, the activity view, issue counts | choosing a scheme or a destination |
| Navigators | Project (tree, filter), Find, Issues, Reports | Source Control, Bookmarks, Tests, Debug, Breakpoints |
| Editor | tabs, jump bar, highlighting, minimap, find and replace, issues underlined | completion, Quick Help, jump to definition, split editors |
| Debug area | the console, with a filter | the debugger: variables and stepping |
| Inspectors | File | History, Quick Help |
| Product | Build, Run, Test, Analyze, Clean, Stop, through the `sable` command | schemes |
| Open Quickly, Quick Actions | files by name; every command | symbols |

A program run from Den has its output in the console and nothing to read: a
terminal needs a pseudo-terminal
([SableLang/Platform#115](https://github.com/SableLang/Platform/issues/115)).
On macOS the menus are in the system's menu bar and the toolbar is the window's
title bar; elsewhere the menus are in the window.

## Options

```bash
sable run --release -- ~/Projects/SableLang/Anbu --theme light
```

- `<folder>`: the project to open (the working directory by default).
- `--open <file>`: a file to open.
- `--theme dark|light|system`: the appearance (dark by default).
- `--navigator <name>`: the navigator to open on (`project`, `find`, `issues`, …).
- `--do <command>`: a command to run once the window is open, by its id in
  `src/Den/DenApp+Commands.sb` (`build`, `quickActions`, …).
- `--ui <folder>`: where Den's own view is read from.
- `--ui-renderer gpu|software`, `--ui-size WxH`, and `--ui-capture <folder>`
  with `--ui-frames N`, which writes the last frame as `frame.png` with no
  window shown: Platform's.

## The modules

| Module | Tier | What it is |
|---|---|---|
| `Den.Toolchain` | core | running `sable`, and reading what it says: actions, runs, issues |
| `Den.Workspace` | core | the project on disk: files, kinds, the manifest, searching |
| `Den` | extension | the application: the stores and the window's wiring |

A core module knows nothing of a window, so it is tested without one. The
view is markup and stylesheets under `ui/`, read when the window opens and
again whenever one is saved: edit them while Den runs.
[CONTRIBUTING.md](CONTRIBUTING.md) has the layout of both.
