# Working on Den: notes for coding agents

Den is an IDE for Sable, shaped like Xcode, written in Sable on Anbu and
Platform. [README.md](README.md) is for Den's users: what it does, and what
is not there yet; [CONTRIBUTING.md](CONTRIBUTING.md) has the layout and the
commands; this file is what to hold to while changing things.

## Ground rules

- **Sable only.** No C, no bindings, no packages but Anbu and Platform. What
  is missing belongs in Sable's standard library, Anbu or Platform.
- **A gap in Sable, Anbu or Platform is fixed there.** Each one found gets an
  issue in its repository, unless it has one. Where Den works round it
  meanwhile, Den gets an issue too, labelled `workaround`, that names the
  upstream issue and lists what to undo once it is fixed; the workaround's
  comment links both.
- **The core modules know nothing of a window.** `Den.Toolchain`,
  `Den.Workspace`, `Den.SourceControl`, `Den.GitHub`, `Den.Vim`,
  `Den.Http` and `Den.Notebook` import neither Anbu nor Platform; what can be
  decided without a window is decided there, and tested.
- **The view is markup and stylesheets.** Elements are made in code only where
  markup cannot (a `TreeView`'s nodes and their icons). Colours are tokens
  from `ui/theme.acss`, in both themes.
- **What only a view needs is in its `@code`.** Text, icons, classes and rows
  worked out for one view, and state nothing else reads (a press, a hover),
  belong to a component under `ui/components/` that takes the model as a
  `@param` and tells its parent by an `@event`: not to a class that copies a
  model into signals and a `MarkupScope`. A class is for what several views or
  commands share, or what outlives the view (`Documents`, `LanguageSupport`,
  `Builder`); what needs no window stays in the core modules. `@code` is
  compiled, so a change to it needs a build; the markup around it does not.
- **What belongs to the project is a `ProjectPart`.** A store that is shown the
  project, is polled or runs something for it adopts the protocol
  (`src/Den/App/ProjectPart.sb`) and goes in `DenApp.parts`; its `close` ends
  every child it started, as one left running keeps Den from ending.
- **A command run for what it prints goes through `Commands`**
  (`Den.Toolchain`): stop it, then run, to ask again. Its runner is a protocol
  (`CommandRunning`), so a test answers without starting anything.
- **Say what is not there.** A part that is not built says so where it would
  be, and under README.md's "Not there yet", with its issue; no made-up data.
- **README.md is written for users.** A change they would notice goes in
  its tour, in their words: what to press and what happens. Workarounds and
  upstream issues go in the Den issue, not there.
- **The frame loop never waits.** What blocks runs in a task and is polled.
- **Breaking changes are fine:** there are no users. No deprecation shims.
- **One type per file, named after it.** `python3 -I
  tools/check-type-files.py`, run by CI, fails when a type in another's file
  is named from elsewhere.

## Building and testing

```bash
sable check --deny-warnings
sable test --doc
sable fmt --check
```

- `sable check` takes about a minute and a build from nothing many: check
  while writing, build to look. The view is compiled in; a change to a
  document or stylesheet under `ui/` needs no build where Den is started with
  `--ui ui`, which reads them from there, or `--hot-reload`, which reads them
  again as they are saved, components' markup too. A handler or an expression
  not compiled before does need one.
- Look at what you changed: `target/release/den --ui-capture captures
  --ui-frames 4` writes `captures/frame.png`, and `--do`, `--navigator`,
  `--open` and `--theme` choose what it shows.
- No test may depend on the clock or the network, or need a window. The
  end-to-end tests (`e2e/`, CONTRIBUTING.md) hold to it too: they turn Den's
  frames themselves, wait for a state and never for a time, and are in a window
  only for a person to watch (`--watch`).
- A change to what a person does in Den, or a new command, gets an end-to-end
  test, or the command a line with why not in `e2e/commands-not-run.txt`.

## Language habits

- `_ = expr` discards a value; `let _ = expr` is a lint warning.
- `match` is a keyword: it is no variable's name.
- A computed property is `var x: T => expr`, or `var x: T { get { ... } }`.

## Commits and issues

- No `Co-Authored-By` lines in commit messages.
- `Fixes #N` only when every "Done when" item of the issue is truly met;
  otherwise `Part of #N`.
- A report or issue says what was not run or not verified, plainly.
