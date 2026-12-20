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
| Toolbar | Run, Debug, Stop, the scheme (chosen, edited, added), the project, its branch (pressed, the branches) and how far it is from its upstream, its pull request on GitHub and its checks (pressed, the Checks window: see [below](#github)), the destination Build builds for (This Computer, an Intel Mac, Linux, Windows, WASI, the browser, the iOS Simulator, Android: each saying what this computer lacks for it, a Linux sysroot added from its menu; kept with the project), the activity view (with how far a build has got, as `sable` says it: a bar, how many of how many and what it is on; the unit alone where the count passes its total, [Rikarin/Sable#1415](https://github.com/Rikarin/Sable/issues/1415)), issue counts | running or debugging on a destination but this computer; what a target needs is looked for where `sable` looks, as `sable target list` names only Linux's ([Rikarin/Sable#1337](https://github.com/Rikarin/Sable/issues/1337), [#141](https://github.com/SableLang/Den/issues/141)) |
| Navigators | Project (tree, filter, follows the file shown, a workspace's members with their versions and kinds or what is wrong with them, or its folders, files made, renamed, moved, copied and deleted: see [below](#files)), Find (in the project or a folder), Issues, TODO (every TODO, FIXME, HACK and MARK in the comments, or the words Settings ▸ Editor names, by file, filtered, read again as files change), Tests (by module and case, filtered by name, tag or failed, run one or the failed, results as they come, listed again when a file with tests is saved), Debug (gauges, threads, the stack), Breakpoints, Reports (each run's output kept), Source Control (see [below](#source-control)) | Bookmarks, dependencies; for files, see [below](#files) |
| Editor | tabs, jump bar (Go to Symbol lists the file's MARK and TODO notes among its declarations), highlighting, minimap, find and replace, issues underlined as they are typed, with the line tinted and, at its right, how many there are and the worst one's message, which a click opens into a menu of them and the language server's fixes, each applied from it, completion, ⌘-click to a definition (the name under the pointer shown as a link while ⌘ is held), uses, Jump to Implementation (there where there is one, else listed), Find Callers and Callees and Find Supertypes and Subtypes (a level at a time, listed in the Find navigator; from the Navigate menu and the editor's context menu), the uses of the name at the caret marked in the file (read and written apart; Next and Previous Use), Expand and Shrink Selection by syntax, rename across the project (F2, the editor's menu, or Rename… beside Find Uses: worked out whole before anything is edited, stopped by a file typed in since or read-only, a refusal said over the field, shown first where it touches more than one file or names in documentation, each file and the type's own file name ticked or not, files not open written without a tab, undone in every file by one Undo in any; the server's doc examples of the type's own file are left, [Rikarin/Sable#1262](https://github.com/Rikarin/Sable/issues/1262)), format a file or a selection, Editor ▸ Structure (block comments, shift left and right, copy, insert, join, sort and trim lines, duplicate, transpose), Selection (all occurrences, all find matches, carets added above and below, back to one), Transformations (upper, lower case, capitalize) and Code Folding (fold and unfold at the caret, all; Xcode's ⌥⌘← and ⌥⌘→, Go Back and Forward moved to Xcode's ⌃⌘← and ⌃⌘→), format on save (in Settings, on to begin with: the lines that differ replaced, one Undo, nothing typed meanwhile lost, a file that does not parse saved as it is), code actions, Quick Help on hover, a call's parameters as it is typed, a chosen call's arguments as placeholders Tab goes round, back and forward by the mouse's side buttons, git's changes by the line numbers, who last changed the caret's line (Blame the Caret's Line; off to begin with), a comparison with the last commit (in a tab of its own, beside the file's), a mark in each test's line number, coloured as it last went, that runs it; a failed test's message at the line that failed; coverage by the line numbers (ran, not run, a branch taken one way only, said at the line's end), hidden on a file changed since and by Editor ▸ Show Code Coverage; Vim's keys (Editor ▸ Vim Keys, or in Settings; off to begin with): normal, insert, visual, visual line and replace modes, shown with the keys pending in the bar under the editor; motions with counts, the operators (`d c y > < = gu gU g~ gc`), text objects (words, quotes, brackets, paragraphs), registers (`"a`–`"z`, appending, `"0`, `"1`–`"9`, `"-`, `"_`, `"+`; yanks to the clipboard in Settings), `.`, `u` and Ctrl-R a whole command at a time, `/ ? n N * #` found as typed and lit, `:noh`, `:s` and `:%s` with ranges, `:w :q :wq :x :wa :qa :e :bn :bp :42`; Control is Vim's, ⌘ stays Den's | split editors, a press on a change's bar; the call and type hierarchies as trees, Jump to Type ([Rikarin/Sable#1200](https://github.com/Rikarin/Sable/issues/1200)), inlay hints and code lenses ([#83](https://github.com/SableLang/Den/issues/83)); in Vim's keys: a tag's text objects (`it`, `at`), `:s` with `c`, Vim's patterns beyond text and `\<` `\>` `\c`, macros, marks, visual block, `gv`, a visual change repeated by `.` |
| Debug area | variables, watches, the console with a filter, and the debugger's bar; the REPL (`sable repl`, with the package's modules or none; an entry at a time, its values, errors and traps; Stop, which ends the session; Restart; Up and Down recall entries, kept in `target/den`; Editor ▸ Send Selection to REPL) | a terminal for the program; several lines and highlighting in the REPL's box, completion there |
| Debugger | see [below](#debugging); seen on macOS only | stopping where an error is thrown, async callers, Linux and Windows |
| Inspectors | File, Quick Help (an issue's code explained) | History, Quick Help for the name at the caret |
| Product | Build, Run, Debug, Test, and a Test menu (this file, under the caret, the failed, what changed; with coverage; Update Snapshots), Code Coverage (all, by folder and by file, missing the most first), Benchmark (all, this file, under the caret, a quick check), compared with a branch or commit or a baseline kept, and the Benchmarks window (median, margin, allocations, the change and `sable bench`'s verdict; each run's samples and the medians over runs as charts, whose series Anbu does not draw yet ([Anbu#597](https://github.com/SableLang/Anbu/issues/597)); samples, processor time, threshold, counters and jobs; a warning when measured on battery, saving power or hot; the baselines, compared with, renamed or removed), the benchmarks in the Tests navigator with their last times, the time beside each benchmark in the editor until the file is edited, Show SIL and Show Assembly of the benchmark under the caret, Fuzz (all, under the caret; each target's inputs replayed, a failing one minimised, the fixed ones cleaned, every one deleted after asking) and the Fuzzing window (each target's last run, inputs tried, corpus, edges and failing inputs; each failing input with what failed and where, to open, replay or minimise; how long, in how many processes, the longest input and its time), a diamond on each test, benchmark and fuzz target coloured as it last went, pressed to run it and with a menu of what Product has for it, the same menu on a row of the Tests navigator (Run, Debug, with Coverage, Show Failure), a failed comparison's two values under it in the console and in its issue, a property test's seed and Run Again with it, what a test printed shown when its row is chosen, the tests passed and failed in the activity view, LLVM's clang from Homebrew given to `sable fuzz` on a Mac, where Apple's has no libFuzzer, Show SIL (a one-file program's) and Show LLVM IR (a package's, as the tests build it) of the function or test the caret is in, from Product ▸ Compiled Code and the editor's context menu, SIL, LLVM IR, assembly and the disassembly coloured, Analyze, Clean, Build With Timing Summary (`--timings`: its report unfolds into the phases, slowest first, with their times and memory; no unit's own time, which sable does not give, [Rikarin/Sable#1354](https://github.com/Rikarin/Sable/issues/1354)), Build Documentation (`sable doc` for the scheme's member, its issues in the Issues navigator, the page it wrote opened in the browser), Stop, Fix All, Format Project, Check Formatting (the files listed in the issues, each with Format), under the scheme chosen, through the `sable` command; New Package and New Package Here; Packages: the dependencies updated and removed, the registry searched and one added (or a folder), the programs installed and removed, the tools listed; Profile Memory (⌘I) and the Memory window, over `sable diag`: the counters each second, the heap by type against a moment marked, what keeps the most alive, the tasks | snapshots that differ in the diff view, past runs with their tests in the Reports navigator, a workspace's members in the Tests navigator and the coverage report ([#82](https://github.com/SableLang/Den/issues/82)); dependencies in the navigator, git dependencies and what is out of date, the profiler ([#80](https://github.com/SableLang/Den/issues/80)); fuzz targets in the Tests navigator, fuzz coverage; documentation of a package whose build generates code, Den's own among them, which `sable doc` cannot write ([Rikarin/Sable#1353](https://github.com/Rikarin/Sable/issues/1353)); a package's function's SIL, and any function's assembly but a benchmark's, which sable does not print ([Sable#1221](https://github.com/Rikarin/Sable/issues/1221)) |
| Open Quickly, Quick Actions | files and symbols by name; every command; any `sable …` typed, run in the console | |
| Toolchains | Window ▸ Toolchains…: the installed ones with the default, the one pinned here and their size; Install a typed version (its output in the console, and Stop), Make Default, Use for This Project, Remove, which asks; Linux sysroots added and removed; the cache's size, what other toolchains built, Prune and Clean, which ask. A project that pins one not installed offers to install it. The language server and the project are read again when the toolchain changes, also when `sable-toolchain` changes outside Den | the versions there are to install ([Rikarin/Sable#1176](https://github.com/Rikarin/Sable/issues/1176), [#1178](https://github.com/Rikarin/Sable/issues/1178)); the toolchain's name in the status bar and the scheme's settings |
| Snippets | View ▸ Snippets (⇧⌘L): Den's own, yours (`~/.den/snippets`) and the project's (`.den/snippets`, committed), a project's over yours over Den's of the same shortcut; searched, Enter or a double press putting one in at the caret; Den's own shown, Make Yours copying one; yours and the project's changed, kept and deleted there. Each is a file of its own, a few `name: value` lines, `---`, then its text with `${1:name}` placeholders. Typing a shortcut offers it in the completion list, marked as a snippet, in Sable files and markup, where its place is (a statement, a declaration, anywhere); it goes in as one Undo, indented to where it goes, and Tab goes through its placeholders. New Snippet from Selection (Editor menu, and the editor's menu). Den's own: Sable's types, protocols, conformances, extensions, initializers, computed properties, functions, tests and statements (`guard`, `iflet`, `for`, `match`, `do`, `defer`, …, after Xcode's), and markup's `@component`, `@code`, `@param`, `@event`, `@if`, `@for` | dragging one into the editor ([#156](https://github.com/SableLang/Den/issues/156), [SableLang/Anbu#645](https://github.com/SableLang/Anbu/issues/645)); the place read from the braces before the caret, as `sable lsp` does not say it ([Rikarin/Sable#1411](https://github.com/Rikarin/Sable/issues/1411), [#161](https://github.com/SableLang/Den/issues/161)); Surround With ([#157](https://github.com/SableLang/Den/issues/157)), postfix templates ([#158](https://github.com/SableLang/Den/issues/158)), variables ([#159](https://github.com/SableLang/Den/issues/159)), file templates of one's own ([#160](https://github.com/SableLang/Den/issues/160)) |
| Scratch files | File ▸ New Scratch File, kept in `~/.den/scratches`; Editor ▸ Run Scratch File sends each entry to `sable repl` with the package's modules, and what each gives is shown at the end of its last line until the file is edited; an entry stopped after 30 s; the language server's issues, completion and hover in it, as the package's modules are read | listed in the navigator, run as it is typed, compiled by itself, Make It a File of the Project or a Test |
| Notebooks | File ▸ New Notebook makes a `.sbnb` file with the imports and an empty cell, and New Notebook from Template one with a Markdown cell, a frame and its chart. A notebook can be anywhere in a project, and no `sable` command reads it: Sable whose cells begin at `// %%`, Markdown ones at `// %% [markdown]`, calling [SableLang/Notebook](https://github.com/SableLang/Notebook)'s `show` and `plot`. It opens as a page of cells, as JetBrains' and Jupyter's do: each code cell edited where it is, coloured as Sable, with its run button and run number; each Markdown cell drawn (`MarkdownView`), edited when double-clicked and drawn again by ⇧↩ or Done; the chosen cell's tools move it, turn it to code or Markdown, add a cell after it and delete it; Clear Outputs on the bar (and Editor ▸ Clear Notebook Outputs) clears what every cell showed, and a cell's tools what it did; play becomes stop, with a spinner, while it is read, built or run, and it is not run again meanwhile; each edit written back into the file, which is saved, compared and reverted as any file is. ⇧⌘↩ runs it from the top, ⇧↩ through the chosen cell, built as dev in a package Den writes in the project's target/notebook (or ~/.den/notebooks) with the project's dependencies, the project itself where the notebook imports one of its modules, Notebook and DataFrame. Under each cell, what it printed and showed: text, Markdown, charts (drawn from SVG), frames as tables paged 25 rows at a time, the rest of a large one asked of the program as it is paged to, each column's type, nulls and range in a tooltip; a build's errors and a trap under their cell | each run is from the top and rebuilds (Rikarin/Sable#1185, #1372); a cell's editor has no completion, issues, hover, Vim keys or find (the language server reads no `.sbnb`), and its lines do not wrap, as its height is counted from its lines (#143, SableLang/Anbu#625); its editor and Markdown are found in the page after each change, not bound by the markup (#144, SableLang/Anbu#626, #627); no picture but SVG, no variables view, no export |
| Projects | Open Recent Project (⌥⌘P) switches in place; each reopens the files it had open (kept in `~/.den/recents.json`); the welcome window (⇧⌘1), shown when the project's window is closed (⇧⌘W) or Den starts with no folder named, as Settings say: New Project, Open, Clone, the projects opened before with their branch, filtered as typed | more than one window; in the welcome window: pinning, Show in Finder and Locate for a recent project, arrows to move in the list, a folder dropped on it, staying open with no window on a Mac ([#78](https://github.com/SableLang/Den/issues/78)) |
| Settings | the window (⌘,): General (start, reopened files, asking before quitting), Appearance (light, dark or the system's, the accent, reduced motion), Editor (font, size, line height, indentation and taking it from the file, closed brackets, wrapping, line numbers, minimap, sticky scroll, whitespace, guides, rulers, the caret, Vim's keys), Saving (by itself on leaving Den or after a pause, organised imports, format, trailing spaces, a final newline), Source Control and Key Bindings; a project's own, `.editorconfig` and settings for one language over them (see [below](#settings)); a search across them, Reset, Open as Text, and each page and setting in Quick Actions; kept in `~/.den/settings` and `~/.den/keys.yaml`, read again when changed by hand or by another Den; a file that cannot be written leaves the change in force until Den ends, and says so; ⌘+ and ⌘− for the editor's font | themes ([#146](https://github.com/SableLang/Den/issues/146)), import from VS Code and export ([#147](https://github.com/SableLang/Den/issues/147)), the other pages ([#148](https://github.com/SableLang/Den/issues/148)), key binding presets ([#149](https://github.com/SableLang/Den/issues/149)), line endings, encoding and the interface's size ([#150](https://github.com/SableLang/Den/issues/150), [SableLang/Anbu#614](https://github.com/SableLang/Anbu/issues/614)), a language's settings and file types in the window ([#151](https://github.com/SableLang/Den/issues/151)), checked by keyboard and screen reader ([#152](https://github.com/SableLang/Den/issues/152)) |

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
or `sable.lock` changes.

A workspace (`workspace.sb`) opens as one project:
- **The navigator** lists its members at the top, each with its version and kind. A member whose folder is not there, or whose manifest has an error, is shown in its place with the reason, and the others are kept as the toolchain last said ([Rikarin/Sable#1204](https://github.com/Rikarin/Sable/issues/1204), [#1205](https://github.com/Rikarin/Sable/issues/1205)). The switch beside the filter shows the folders instead. The top row opens `workspace.sb`, and saving it reads the project again.
- **Members:** File ▸ New Package in Workspace (`sable new`, which adds it), Add Package to Workspace, and Remove from Workspace, which leaves the folder alone. File ▸ New Workspace makes one in a folder, and Make a Workspace of This Package makes one around the package open (`members: ["."]`). Den edits `workspace.sb`'s list itself, as no command does ([Rikarin/Sable#1206](https://github.com/Rikarin/Sable/issues/1206), [#107](https://github.com/SableLang/Den/issues/107)).
- **Schemes:** a program's scheme is of its member (`-p`); Product ▸ Build All Members builds every one. Opening a member's folder offers its workspace.
- **The language server** is started at the workspace's root, where it sees every member. A scheme is a program with its profile, features,
arguments, environment and folder; they are kept for each project, outside
it, with the breakpoints. Den finds `sable` in `SABLE`, else in
`~/.sable/bin`, else on the path, and says how to install it where none is.

Run builds the scheme's program, then starts it with its output on a pipe,
written as each line ends (`SABLE_LINE_BUFFERED`), and the line typed under the
console as its input. It has no terminal: a terminal of its own needs a
pseudo-terminal from Platform
([SableLang/Platform#115](https://github.com/SableLang/Platform/issues/115)).
One that is debugged reads the lines typed under the console too.

## Files

The project navigator's context menu makes, opens, renames and deletes what
it is pressed on, a secondary press selecting it first:
- **New File ▸ a kind** (Sable File, Type, Test, Anbu Markup, Component,
  Stylesheet, Markdown, Empty File) and **New Folder** put a row where the
  name is typed: into the folder selected, or beside the file. Enter makes it
  and opens it; Escape leaves nothing. A kind gives the name its extension
  and the file its first lines, with the module the folder's other files have
  (or one made of the folders under `src`). `a/b/c.sb` makes the folders.
- **Rename** (the menu, F2, or Enter on a Mac) selects the name without its
  extension.
- **A name that will not do** is said under the tree as it is typed: empty,
  taken, characters refused, `.` or `..`. A change of case alone works.
- **Delete** (the menu, ⌘⌫, Delete) moves to the system's trash and says how
  many. It asks first where an open file has unsaved changes. Where there is
  no trash it asks, and the deletion is for good.
- **Cut, Copy, Paste** (⌘X, ⌘C, ⌘V with the tree focused) and **Duplicate**
  (`name copy.sb`). Where a name is taken, Quick Actions offers Replace (what
  is there goes to the trash), Keep Both or Skip, for one or all the rest.
  Nothing is written over unasked. A folder is not moved into itself.
- **Several at once** by Shift (⌘-click on a Mac waits on
  [SableLang/Anbu#551](https://github.com/SableLang/Anbu/issues/551)); one at
  a time by dragging it onto a folder.
- **Compare with Last Commit** (the menu, or ⌘D in the tree) shows the file
  chosen beside its last commit, in a tab of its own, in the repository it
  is in; a folder, or several, has no one diff.
- **Undo File Change** (⌘Z in the tree) takes back the last of these:
  what was made or copied goes to the trash, a move is moved back, and what
  was deleted is put back from the trash.
- **The rest of the menu:** Copy Path, Copy Relative Path, Show in Finder,
  Find in Folder…, Collapse All.

The tree itself:
- **Typing** goes to the next name shown that begins with what was typed;
  letters within a second make one prefix, and the same letter again goes on.
  It reads keys by their place on a US keyboard until Anbu's tree takes typed
  text ([#153](https://github.com/SableLang/Den/issues/153),
  [SableLang/Anbu#644](https://github.com/SableLang/Anbu/issues/644)).
- **The folders open** are kept with the project, in `~/.den/recents.json`,
  and opened again with it.
- **A folder that holds one folder alone** is shown with it on one line
  (`src/Den.Toolchain/`), and **hidden files** are shown or not (`.git`
  never): Settings ▸ Navigators, compacted and hidden to begin with.
- **The file shown** is followed in the tree, as Settings ▸ Navigators say;
  with it off, Reveal in Navigator does it once.
- **A file's errors**, or else its warnings, are counted after git's letter,
  and a folder's from what is under it, as the Issues navigator has them.

Open tabs follow a rename or a move, keeping their text and their undo, and
the language server is told. Not yet:
- the code that names a file following it
  ([#74](https://github.com/SableLang/Den/issues/74));
- dragging several, copying by drag, drops from outside, and Finder's
  clipboard; a large copy as a task
  ([#75](https://github.com/SableLang/Den/issues/75));
- Open to the Side, with split editors
  ([#87](https://github.com/SableLang/Den/issues/87)), and Open in Terminal,
  with a terminal ([#13](https://github.com/SableLang/Den/issues/13)).

## Source Control

Den runs `git` itself, so the user's settings, hooks, signing and credentials
work as in a terminal; every command it runs for the user, and what git said,
is in the console. In the Source Control navigator, Changes lists what is in
conflict, staged, not staged and untracked, each staged, unstaged or
discarded by its buttons (discarding asks; an untracked file goes to the
trash), with
the message, Amend and Sign off under it, and Commit or Commit and Push; a commit whose staged changes add a TODO note, or made while the project has errors, asks first (Settings ▸ Source Control). A
file pressed is compared in the editor area, the file as it is on the right,
editable. History has the commits with their lanes, filtered by what is typed,
of the branch or all; a commit chosen shows its message and its files, each
compared with the commit before. A merge, rebase, cherry-pick or revert under
way has a banner with Continue, Skip and Abort, and a file in conflict takes
ours or theirs, or is edited and staged.

The project navigator has git's letter by each changed file, a dot by its
folders, and what git ignores greyed. In the editor, a bar by the numbers of
the lines put in, changed or after some taken out, as it is typed, and at the
end of the caret's line who changed it last; Stage and Discard Change at
Caret, and Show Commit of Line, are in the Source Control menu, as a press on
the bar needs [SableLang/Anbu#549](https://github.com/SableLang/Anbu/issues/549).
The menu has the rest: Pull, Push (a new branch's upstream set; one refused
offers to pull), Fetch, Stop; branches (switch, bringing or stashing the
changes, new, rename, delete, a remote one, a tag), merge and rebase, said
first what they do; stashes; worktrees (listed, made from a branch, a remote
one or a new one beside the main one, opened in a window of their own, which
is another Den, removed asked first, and those whose folders are gone
forgotten; a worktree's git folders, outside the project's, watched too);
remotes (listed, added and fetched, renamed, given another address, removed
asked first; a new branch pushed to origin or the only remote, and where there
are several and none is origin, to the one chosen); submodules (each as it is
against its record, checked out or updated, one or all); the history of a file
or of its selected lines;
Show Authors; cherry-pick, revert, reset and tag the commit chosen; Create
Repository, Clone Repository, and Set Author for a repository whose author is
not set. Nothing that loses work happens unasked, and what can be brought back
is said how.

A project may hold more than one repository: a submodule, a clone in one of its
folders. Den finds them as the project opens, after a command that may make one
(a submodule's, a clone, a worktree) and when the folder is read again; the
Source Control navigator then names the repository it shows, pressed (or
Source Control ▸ Repositories…) to show another, each with its branch and how
many changes it has, and its commands, the commit and the history are that
one's. The project navigator's letters and the editor's bars are those of the
repository each file is in, and what git does in each is seen. The toolbar's
branch is the shown repository's. [SableLang/Den#127](https://github.com/SableLang/Den/issues/127) has
what is not built.

### GitHub

Where the repository's remote is on GitHub (or on an Enterprise host named in
Settings ▸ Source Control), the toolbar shows, beside the branch, its pull
request and how the checks of the commit checked out went: running, passed or
failed. Den asks GitHub's API itself, every 15 seconds while a check runs and
every 2 minutes otherwise, an answer not changed costing no request. In a fork,
the pull request is looked for in `upstream`, the branch in `origin`.

Source Control ▸ Sign In to GitHub uses the account `gh` is signed in to, once
chosen there, or a token pasted in, kept in the system's keychain and sent to
GitHub alone; with neither, a public repository's checks are read. The Checks
window (pressing the toolbar's badge) lists each run of the commit and its
jobs; a job chosen shows its steps and its log, its groups folded but those
with an error, searched as typed; its buttons run the failed jobs or all again,
cancel the run, and open it on GitHub. A failed job's annotations at files,
or else the toolchain's errors in its log, become issues in the Issues
navigator, said to be the CI's and of which commit. Create Pull Request fills
its title and description from the branch's commits and the repository's
template, pushes the branch where it is not, and asks for the reviewers and
labels typed; Open on GitHub and Copy Link to Line give the shown file's page at
the commit, not the branch. A notice of checks that ended is in the console,
until Platform can post one to the system
([SableLang/Platform#146](https://github.com/SableLang/Platform/issues/146)).
Pull requests and issues of their own are
[SableLang/Den#25](https://github.com/SableLang/Den/issues/25)'s next stages.

On macOS the menus are in the system's menu bar and the toolbar is the window's
title bar; elsewhere the menus are in the window.

## Settings

The settings in force for a file come from, from the least to the most:

1. a setting's default;
2. **yours**, in `~/.den/settings`, for every project;
3. yours **for the file's language**: under a `[sable]` line (or
   `[markdown]`, `[axml]`, by the name the status bar gives the language);
4. what **`.editorconfig`** says of the file: `indent_style`, `indent_size`,
   `tab_width`, `trim_trailing_whitespace`, `insert_final_newline` and
   `max_line_length`, from the file's folder up to one with `root = true`;
5. **the project's**, in `.den/settings` in it, which can be committed: a
   value there is over each person's own, also where it is the default;
6. the project's for the language.

A project, a language and `.editorconfig` give only what is a file's:
indentation and taking it from the file, closed brackets, rulers, format on
save, organised imports, trailing spaces and the final newline. A project
gives the notes listed and checking before a commit too; the rest (the font,
the theme, Vim's keys, …) is each person's alone. Indentation a project or
`.editorconfig` gives is not read from the file's text.

With a project open, the Settings window shows **You** or **This Project**;
under a setting whose value in force for the file shown is another, it says
which and where from. Reset in This Project takes the setting out of the
project's file. Open as Text opens the file shown, made where there is none.
The settings for a language are written in the file; the window shows them
in force but does not set them.

## Debugging

Den debugs through LLVM's `lldb-dap`, which comes with Xcode and its command
line tools; `LLDB_DAP` names another. Debug builds the program with its debug
information and starts it; a click beside a line's number, or `⌘\`, puts a
breakpoint there.

- As in Xcode, a click on a breakpoint turns it off and on. Its menu (the
  secondary button) has Edit Breakpoint, Enable or Disable, Disable Other
  Breakpoints, Delete, Add to (or Move to) Group, Enable or Disable Group,
  Remove from Group and Reveal in Breakpoint Navigator.
- Edit Breakpoint is a popover under the breakpoint, from its menu in the
  gutter or the navigator. In it a breakpoint may have a condition, hits to ignore,
  a message to log in place of stopping, another it waits for, the one thread
  it stops (by number or name), a group, and whether it goes once stopped at. They are kept for each project, outside it, with the
  watches and the schemes. A breakpoint has no name, and logging is its only
  action.
- The Breakpoint navigator is as Xcode's: the project with how many there are
  and how many are off, each file folded by its arrow, and each breakpoint by
  the declaration it is in and its line. Its flag turns it off and on, a click
  shows its line, and the secondary button opens the same menu as the gutter.
  Groups are listed first, each folded by its arrow, its flag turning all of
  it off and on; a breakpoint's menu adds one to a group or moves it.
- Stopped, the line and why are shown in the editor with what its names hold.
  The variables can be opened and set; the console evaluates, and takes lldb's
  own commands after `lldb`.
- A trap stops at the program's own line, with its message.
- Also in the Debug menu: one test, a running process, a core dump, running to
  the caret's line, stepping into one call of a line or by an instruction.
- The disassembly is a tab that follows each stop and the frame chosen, its
  instruction marked; a click beside an instruction stops there (for the run).
  A step by an instruction into code with no source shows it there.
- Memory is a tab at an address typed, or a variable's: read on as it is
  scrolled and again at each stop, the bytes that changed in red; a line
  chosen is written from bytes typed in hex.

[SableLang/Den#11](https://github.com/SableLang/Den/issues/11) has what is
left, and what has not been tried.

## Options

```bash
sable run --release -- ~/Projects/SableLang/Anbu --theme light
```

- `<folder>`: the project to open (the working directory by default).
- `--open <file>`: a file to open, at a place where one follows it
  (`src/lib.sb:3:12`).
- `--theme dark|light|system`: the appearance for this run, over the setting (Appearance in Settings, dark by default).
- `--navigator <name>`: the navigator to open on (`project`, `find`, `issues`, …).
- `--do <commands>`: what to do once the window is open, with commas between,
  each as soon as it can be: a command by its id in
  `src/Den/App/DenApp+Commands.sb` or `src/Den/Debug/DenApp+Debug.sb` (`build`, `debug`,
  `stepOver`, …), `>text` to choose in the palette one opened, and `=text` or
  `<text` to type a line under the console where the program is stopped, or
  while it runs.
- `--ui <folder>`: where Den's own view is read from: by default the `ui/`
  folder above the program, which a release build still needs, as Anbu
  compiles only its components in
  ([SableLang/Anbu#628](https://github.com/SableLang/Anbu/issues/628), #145).
- `--hot-reload`: the view's documents and stylesheets watched, and read again
  as they are saved; without it, read once when the window opens.
- `--ui-renderer gpu|software`, `--ui-size WxH`, and `--ui-capture <folder>`
  with `--ui-frames N`, which writes the last frame as `frame.png` with no
  window shown: Platform's.

## The modules

| Module | Tier | What it is |
|---|---|---|
| `Den.Toolchain` | core | running `sable` and the programs it builds, and reading what it says: commands, runs, issues, tests, coverage, fixes, and its language server |
| `Den.Workspace` | core | the project on disk: files, kinds, the package as the toolchain describes it, schemes, what is kept of it, searching, naming and moving files; the settings and their file |
| `Den.SourceControl` | core | running `git` and reading what it says: the state of the repository, branches, history and its graph, blame, stashes, worktrees, remotes, submodules, the repositories in a folder, a change made into a patch |
| `Den.GitHub` | core | asking GitHub's API, beside the frame loop and with ETags, and reading its answers: a remote's repository, a branch's pull request, runs, jobs and their steps, annotations, a job's log and the errors in it |
| `Den.Notebook` | core | notebooks: a `.sbnb` file's cells (`// %%`), the program and the package Den runs for one, and reading what SableLang/Notebook's `show` writes: a run's output by cell, its tables paged |
| `Den` | extension | the application: the stores and the window's wiring |

A core module knows nothing of a window, so it is tested without one. The
view is markup and stylesheets under `ui/`, read when the window opens and
again whenever one is saved: edit them while Den runs.
[CONTRIBUTING.md](CONTRIBUTING.md) has the layout of both.
