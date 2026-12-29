# Den

Den is an IDE for [Sable](https://github.com/Rikarin/Sable), laid out like
Xcode: navigators on the left, the editor in the middle, the debug area below
and the inspectors on the right. It is written in Sable itself, on the
[Anbu](https://github.com/SableLang/Anbu) UI toolkit and
[Platform](https://github.com/SableLang/Platform).

Den is young. Most of what you need to write, build, test, debug and commit a
Sable project is there; what is missing is listed under
[Not there yet](#not-there-yet). It is used day to day on macOS; Linux and
Windows build but are less tried.

## Getting started

You need:

- **Sable 0.29.0**, from the installer (`~/.sable/bin/sable`). A project that
  pins another version offers to install it.
- **On Linux, a desktop with Wayland**: X11 is not supported. **On Windows,
  `SDL3.dll`** from [SDL's releases](https://github.com/libsdl-org/SDL/releases)
  beside the program. A Mac needs neither.
- **git**, for Source Control.
- **lldb-dap**, for debugging: it comes with Xcode's command line tools on a
  Mac (`LLDB_DAP` names another).
- Optional: **gh**, signed in, for GitHub; **clang from Homebrew** for fuzzing
  on a Mac, as Apple's has no libFuzzer.

Build and start Den from this repository:

```bash
sable run --release
```

Build it optimised: a dev build is slow to draw. The first build takes several
minutes, as Platform and Anbu are compiled with it; later ones reuse them.

Den opens the folder it is started in. To open another, name it:

```bash
sable run --release -- ~/Projects/my-package
```

It opens in a window of its own and the command returns; where a Den has that
folder open already, that one comes to the front. With no folder, Den shows the welcome window (⇧⌘1); closing a project with
the red button or ⇧⌘W comes back to it:

- **Projects you opened before** are listed with their folder, branch and when
  you last opened them. Type to filter, move with the arrows, and press Enter
  or double-click to open; Enter alone goes on with the first. Right-click for
  Show in Finder, Copy Path, Pin to Top and Remove from List, which never
  touches the files. One that has moved is greyed: Locate… finds it again.
- **New Project…** makes a program, a library, a workspace or an Anbu
  application, in a folder you choose, as a git repository if you like. What
  is wrong with a name is said as you type it.
- **Open…**, **Clone Repository…** and **New Scratch File**; or drop a folder
  on the window.
- ⇧⌘1 shows it over an open project too, in a window of its own.
- **No Sable on this computer?** The window says so, and **Install Sable** gets
  the latest release and puts it in `~/.sable`. Until it is there, the ways to
  open or make a project are off. If something else is still missing, such as
  Apple's command line tools, the window says what to run.
- Escape leaves it. With no project open, on a Mac Den stays in the Dock, whose
  icon brings the window back; elsewhere Den quits.

File ▸ Open Recent has the same list, and Clear Menu, which keeps the pinned
ones. A project comes back with its open files, its panels, and its window
where it was.

On Linux and Windows, read ⌘ as Ctrl throughout.

## A tour

### The window

| Part | Show or hide | What is in it |
|---|---|---|
| Toolbar | | Run (⌘R), Debug (⇧⌘R), Stop (⌘.), the scheme (⌃0) and destination (⌃⇧0), and the activity view: what is running, how a build went, a line along its bottom while a build runs, and the error and warning counts |
| Navigators | ⌘0; ⌘1–⌘9 nine of them | Project, Source Control, Bookmarks, Find, Issues, TODO, Tests, Debug, Breakpoints, Reports, Relations |
| Editor | | tabs (⌘W closes; ⇧⌘[ and ⇧⌘] move between), the jump bar, the file |
| Debug area | ⇧⌘Y | variables and watches, the console with a filter, the REPL, the terminal (⌃`) |
| Inspectors | ⌥⌘0 | the file, Quick Help, the file's structure |

Two commands reach everything else: **Open Quickly** (⇧⌘O) finds a file or a
symbol by name, and **Quick Actions** (⇧⌘A) runs any command by name, any
setting, or any `sable …` you type.

### Finding your way

- **Open Quickly** (⇧⌘O): parts of a name are enough, so `PrWa` finds
  `ProjectWatcher`. Files you were in lately come first. **Libraries**,
  beside the box, adds the types of your dependencies and of the standard
  library, after the project's own.
- **Uses** (⇧F12): Find Uses of Name lists every use by file, with its line and
  whether it is read or written there, in `.axml` documents too. The list
  stays until you ask for another; ⌃⌘↓ and ⌃⌘↑ go through it. Peek Uses
  (⌥Space) shows them in place.
- **Calls:** Find Callers (⌃⇧⌘H) and Find Callees show a tree: open a function
  for its own callers, as far as you want. A press goes to the call itself.
  The button under the tree adds the standard library's functions.
- **Types:** Type Hierarchy (⌃⌘T) shows what a type is a kind of, what is a
  kind of it, and the members of each. A protocol or a class of a dependency
  shows the types of your project that are one directly.
- These three are in the Relations navigator, which says when a file it lists
  has changed since; Ask Again brings it up to date.
- **The jump bar** ends with the type and the member the caret is in. Press a
  step for what is beside it: the files of a folder, the members of a type.
- **Structure** (⌘F12) lists what the file declares, beside the editor, and
  follows the caret.
- **Where you were:** Recent Files (⌘E) and Recent Places (⇧⌘E), each place
  shown by its line.
- **Bookmarks:** ⌥⌘K marks the caret's line, and takes the mark away; ⌥⌘L goes
  to the next. The Bookmarks navigator lists them, and names them. Den keeps
  them with the project, for you alone, and they move with their lines.
- **Related Items** (⌃1): of a type, its extensions, its tests, the documents
  that use it; of an `.axml` document: its code, its style, the types it is
  given, and where it is used.
- **Find by Structure** (⌥⇧⌘F) looks for code by its shape: `_` stands for
  anything and `…` for any other arguments, so `run(…, changes: false)` finds
  the calls of `run` given `changes: false`. It compares names, not what they
  mean: another function called `run` is found too.
- **Notes in the code** (View ▸ Notes in the Code, or Settings ▸ Editor): the
  types the compiler worked out, the names of parameters in calls, how often
  each declaration is used and what implements a protocol, and Run and Debug
  over each test. They are off until you turn them on.

### Writing code

What the editor knows of Sable comes from the toolchain's own language server,
`sable lsp`. It checks the whole package when it starts, which takes a few
seconds; the bar under the editor says so.

- **As you type:** completion (a call goes in with its arguments as
  placeholders Tab moves between), its parameters as you type a call, errors
  and warnings underlined with the line tinted and the worst message at its
  end, and the uses of the name at the caret marked.
- **Moving around:** ⌘-click to a definition (also in dependencies and the
  standard library, read-only), Jump to Implementation (⌃⌘I), Jump to Type
  (⌃⇧⌘J: the type of the name at the caret), Go to Symbol in File (⌥⇧⌘O), Next
  Issue (⌘'), Back and Forward (⌃⌘← and ⌃⌘→, or the mouse's side buttons).
  See [Finding your way](#finding-your-way) for the rest.
- **Diagrams:** Navigate ▸ Module Dependencies draws the project's modules,
  each above the ones it imports, coloured by member, with the packages they
  use; imports that go round in a cycle are marked, and a switch adds the
  standard library. Navigate ▸ Type Diagram draws the type at the caret with
  its supertypes and subtypes: press a type to add its next level, press it
  again to open it. Export PNG or SVG saves the picture.
- **Canvas:** View ▸ Canvas (⌥⌘↩) shows an Anbu component beside its `.axml`
  file, live, with a tab for each `@preview` the file declares: point at it,
  press it, scroll it and type in it as in the program. What you type in the
  markup or in a stylesheet shows as you type, before you save. Drag the
  line beside the editor to give the canvas more room, and choose the size
  under the tabs: the preview's own, Full, Responsive (drag its edges), a
  shape such as 16:9, or a phone, a tablet or a desktop, drawn smaller where
  it does not fit; what was done in the component is kept as the size
  changes. Show Source goes to where the preview is written. A mistake leaves the last good preview,
  dimmed, with the mistake above it: press it to go to the line. The
  component runs in your own program, so its `main` has to answer when it is
  asked; the canvas shows the lines to add. The first time waits for a debug
  build, and so does a change to `@code` or to a preview's values once it is
  saved.
- **Changing code:** Rename across the project (F2), worked out whole and
  shown first where it touches more than one file, undone everywhere by one
  Undo. On a `module` line or an `import` it renames the module: every import
  of it in the workspace, the names written with it in front, the manifest and
  its folder. Code actions and fixes (⇧⌘.); Expand and Shrink Selection; ⌃⌘E puts
  a caret on each use of the name at the caret in the file, to type over all at
  once; ⌘/
  comments the selected lines, in the way of the part they are in, or takes
  the comment out; Editor ▸
  Structure, Selection, Transformations and Code Folding.
- **Spelling:** a misspelled word has a green wave under it, in comments,
  strings, Markdown and the names a file declares, as your system's dictionaries
  have it. With the caret on it, ⇧⌘. suggests what it may be; for a name, that
  renames it everywhere. The same menu learns the word, for you or for the
  project: those go in `.den/words.txt`, to share by committing. Names the
  project declares are never wrong in a comment. Settings ▸ Editor turns it off
  and says the language, English by default. On Linux it needs Enchant and a
  dictionary (`apt install libenchant-2-2 hunspell-en-us`).
- **Refactoring** (the Refactor menu, a right-click, or **Refactor This**, ⌃T,
  for all that can be done at the caret or the selection):

  | | |
  | --- | --- |
  | **Extract** | a variable (⌥⌘V), a function (⌥⌘M), a constant, a parameter; of a type, a protocol, an extension or a superclass |
  | **Inline** (⌥⇧⌘N) | a local, one call of a function, or every call, the function removed |
  | **Change Signature** (⌘F6) | add, take out, reorder and rename parameters, their types and defaults, with every call |
  | **Move** | a declaration to another file, there or new; a type to a file of its own |
  | **Convert** | between a function, a property and a closure; `if`, `guard` and `match`; a closure in the parentheses or after them |
  | **Generate** (⌃↩) | an initializer, equality, a hash, a description, overrides |
  | | Add Explicit Type, Encapsulate Property, Organize Imports |

  What does not apply is greyed. One that cannot be done says why at the
  caret. After an extract the new name is selected wherever it is used: type
  to name it. A change to what is not on screen is shown first, each file and
  each of its changes with a tick; one Undo takes it back in every file.
- **Pasting** indents the lines as the place they go to is (Settings ▸ Editor
  turns it off); ⌥⇧⌘V pastes them as they were. ⇧⌘V lists the last twenty
  texts copied in Den. ⌃I indents the selected lines again, as the formatter
  would, and changes nothing else in them.
- **Folding:** press the mark beside a line, or ⌥⌘← and ⌥⌘→ at the caret. With ⇧
  too they fold and unfold every function, ⌃⇧⌘← and → the comment blocks, and
  ⌃⌥⌘← and → everything. What you leave folded is folded when you come back.
- **Macros:** ⌃⌘R starts recording what you type and press in the editor, and
  ends it; the bar under the editor says it is on. ⌃⌘P plays it at the caret,
  ⌃⇧⌘P as many times as you say; one Undo takes it all back. The last one is
  kept until you quit.
- **Snippets:** type a snippet's shortcut (`guard`, `for`, `match`, `test`,
  `struct`, `@component`, …) and choose it from the completion list; Tab
  moves through its placeholders. View ▸ Snippets (⇧⌘L) lists them all, puts
  one in, and makes, changes and deletes your own. Editor ▸ New Snippet from
  Selection starts one from code you selected. Yours are kept in
  `~/.den/snippets`, a project's in `.den/snippets` to share by committing.
  A snippet can name what is filled in as it goes in: `$SELECTION`,
  `$CLIPBOARD`, `$TM_FILENAME_BASE`, `$MODULE`, `$TYPE` (the type at the
  caret), `$CURRENT_YEAR` and others, which the library lists. Editor ▸ Insert
  Snippet picks one by name.
- **Postfix templates:** type `.` and a name after an expression to write what
  goes around it: `ready.if`, `name.iflet`, `items.for`, `result.match`,
  `load().let`, and `guard`, `var`, `return`, `print` and `not`. The list marks
  each as a template and has only those that fit the expression's type.
- **Surround With:** select some code, then Editor ▸ Surround With… (or the
  editor's menu) to put it inside an `if`, `if let`, `for`, `while`, `do` /
  `catch`, `defer` or a closure, or in markup an `@if`, an `@for` or an
  element. Your own snippets that hold `$SELECTION` are listed too.
- **Symbols:** View ▸ Symbols shows about 7,200 icons an Anbu program can
  draw by name. Search by name or tag, click one to look at it, and
  double-click it or press Enter to put it in at the caret: as an `<Icon>` in
  markup, or as its name in Sable code. Copy Name copies the name. If your
  program includes the library under a prefix, type it in Prefix.
- **Formatting:** Format File, Format Selection, and on save (on to begin
  with). Saving can also organise imports and apply the lints' fixes (both
  off to begin with). None of them touches a file that does not parse, and
  nothing you type while they run is lost.
- **Git in the editor:** a bar by the line numbers of each line added or
  changed. Press it to see what was there before, and to stage or discard
  that change alone; press it again to close it. Also who last changed the
  caret's line, or every line (Settings ▸ Source Control); Compare with Last Commit (⌘D in the project navigator).
- **Tests in the editor:** a mark by each test, coloured as it last ran, that
  runs it; a failed test's message at the line that failed; coverage by the
  line numbers.
- **Vim's keys** (Editor ▸ Vim Keys): normal, insert, visual, visual line
  and replace modes, motions with counts, operators, text objects, registers,
  `.`, search, `:s`, and `:w :q :wq :e :bn`. ⌘ stays Den's.

Other languages (Markdown, JSON, …) are coloured, with no more than that; Anbu
markup and stylesheets have a section of their own, next.

### Anbu markup and stylesheets

In an `.axml` or `.acss` file, with nothing to install:

- **As you type:** completion of elements (Anbu's controls and your own
  components), their attributes, `@param`s and events, the names of `@code`,
  and classes; in a stylesheet, of properties, their values, elements, classes
  and design tokens in `var(--…)`. An element nobody declares, a `@param` not
  given, a property or a value Anbu does not read, a token no sheet gives a
  value, and a token with a value in the light or the dark theme alone are
  underlined, and are in the Issues navigator while the file is open.
- **Jump to Definition** (⌘-click): an element goes to its component's file, an
  attribute to its `@param`, `@name` to its line in `@code`, a class to its
  rules, a rule's class to the elements that have it, and a token to where it
  is given its value. A name that belongs to your Sable code, as
  `openBookmark` in `@den.openBookmark`, goes to what the project declares by
  that name: by the name alone, so there may be several to choose from.
- **Find Uses** (⇧F12) and **Rename** (F2) of a component, a class or a token
  go through every document and stylesheet, and a token's through the strings
  of the Sable code too. Hover an element, an attribute or a token for what it
  is; a token shows its value in both themes.
- **Colours:** a swatch before each colour written out, and before each token
  that is one, as the theme you are in has it. Press the swatch, or Editor ▸
  Edit Color…, to change a written colour in a picker: it is put in the file,
  as `#rrggbb`, when the picker closes. For a token it shows both themes'
  values; press one to go to where it is given.
- **Extract Component:** select elements, then Editor ▸ Extract Component… and
  name it. They move to `ui/components/`, with a `@param` for each name they
  use and an `@event` for each function they call, and a tag takes their
  place. A type the document does not say is left for you to write, and the
  console says which. Rules in the document's own `<style>` do not move.
- **Format File** lays out a document or a stylesheet.

### Files and the project navigator

- **Make files** with ⌘N, or New File ▸ a kind in the navigator's menu (Sable
  File, Type, Test, Anbu Markup, Component, Stylesheet, Markdown): the file
  starts with the right first lines and module. `a/b/c.sb` makes the folders.
  Your own **file templates** follow Den's kinds there: File ▸ New Template
  from This File makes one of the file shown, with its module and its name
  left to be filled in, and View ▸ Snippets changes and deletes them. A file
  made from one opens with its placeholders to Tab through. They are kept in
  `~/.den/templates`, a project's in `.den/templates`.
- **Call a C library:** File ▸ Bindings from a C Header… writes a Sable file
  with what a header (`.h`) declares, and opens it. It takes the header
  selected or shown, else asks for one; then choose the module, the file,
  and any `-I` and `-D` clang needs. Say what the library is called and which
  folder it is in, and `package.sb` links it; or have it opened as the program
  runs. The console lists what could not be bound. It asks before replacing a
  file. C only: no C++ or Objective-C.
- **Rename** (F2, or Enter on a Mac), **Delete** (⌘⌫, to the trash), **Cut,
  Copy, Paste and Duplicate**, and **drag** files onto a folder (with ⌥ held they are copied). ⌘Z in the
  navigator undoes the last of these, and puts back a file that was replaced.
  Open tabs and breakpoints follow a rename or a move.
  **With Finder** (or Explorer): drop files from it on a folder in the
  navigator to copy them in, copy there and paste here, or the other way
  round. Dropped anywhere else
  on the window they open. While a big folder is being copied you can go on
  working: how far it is shows under the tree, with Stop.
  **Select several** with ⇧ or ⌘ and a click, with ⇧ and the arrows, or all
  with ⌘A; none of them is opened.
  Renaming a file named after its type (`Shape.sb`) offers to rename the type
  too, wherever it is used: both are previewed, made and undone as one.
  A Sable file moved to another module's folder offers to change its `module`
  line, the imports of every file that needs it, and what has to be `public`
  for that. ⌘Z takes all of it and the move back together.
  Moving or renaming a file or folder that `package.sb` or `workspace.sb`
  names (a target's `path:`, the readme) shows you where, and offers to
  update it; ⌘Z takes that back too.
- **Find your way:** type a name to jump to it; Reveal in Project Navigator
  (⇧⌘J); the tree follows the file shown (Settings ▸ Navigators).
- **At a glance:** git's letter by each changed file, what git ignores
  greyed, and a count of errors on a file and the folders above it.
- **Settings ▸ Navigators:** show hidden files, and put a folder that holds
  only one folder on one line (`src/Den.Toolchain`).
- The folders you had open are opened again with the project.

What other programs do to the project is followed as it happens: an open file
that changed on disk is read again, or you are asked if you have unsaved
changes.

### Files that are not code

A file opens as what it is, by its name and what it begins with:

| | |
|---|---|
| **Pictures** (PNG, JPEG, SVG, ICO, GIF, WebP, BMP, TIFF) | drawn on squares that show what is transparent, fitted, at their own size or zoomed, with their size in pixels and on disk |
| **Markdown** | **Code**, **Split** or **Preview**, chosen in the bar over it or in View ▸ Markdown: its text, how it reads, or both, the preview following as you type and scroll. A link in the preview opens the file, or your browser |
| **Fonts** (TrueType, OpenType) | a line in several sizes, and every character it has |
| **CSV and TSV** | a table: press a column's name to sort by it |
| **Other binary files** | said to be so, with their size, and shown as text only if you ask |
| **Anything** | as **Hex**: its bytes, with the offset and the text beside |

- **A text file keeps its encoding and its line endings** as you save it:
  UTF-8 with or without a byte order mark, UTF-16, Latin-1 or Windows-1252.
  The file inspector says which. An old file does not say its encoding: Den
  takes it for Windows-1252 unless `.editorconfig` gives a `charset`. Type a
  character the encoding has not, and saving asks whether to write UTF-8.
- **Open it as something else** with Open With in the navigator's menu, or the
  buttons over the file: an SVG as its text to change it, and Show as Picture
  in the jump bar to go back.
- **A large file** (over 4 MB) opens to be read and not changed, without
  colours; over 64 MB, as hex alone. So does a binary file opened as text, as
  saving it would spoil it.
- **Pictures of a failed test:** Compare Pictures under the failure, or
  Compare Snapshot Pictures…, shows the snapshot beside what the test drew, or
  what differs in red.

### Building, running and testing

A **scheme** is a program with its profile, features, arguments, environment
and working folder (Edit Scheme, ⇧⌘,). The **destination** is what Build
builds for: This Computer, or another system, each saying what this computer
lacks for it.

A scheme can also have:

- **An environment file**, such as `.env`: read each time the program
  starts, and shown in the sheet. Den keeps none of its values. The scheme's
  own variables win over it.
- **Steps before and after:** a shell command or another scheme, run before
  the program is built or after it has ended. A step that must succeed ends
  the run if it fails. The steps after run even when you stop the program,
  but not when you close the project or quit.
- **Several schemes started together,** a server and its client for one:
  tick them under Together. Each has its own tab beside the console, a line
  typed there is that program's input, and Stop ends them all. Debug (⇧⌘R)
  debugs them together: breakpoints stop whichever program gets to them, and
  the Debug navigator lists each program with its threads. The variables,
  the editor and the step buttons are those of the program you choose there
  or by its tab.
- **Shared:** tick it to keep the scheme in the project's
  `.den/schemes.json`, to be committed. Look at the steps of a project you
  did not write before you run it.

- **Build** (⌘B), **Run** (⌘R), **Test** (⌘U), **Stop** (⌘.), **Clean**
  (⇧⌘K). Errors and warnings go to the Issues navigator and the editor. A
  program's output is in the console, and a line typed under it is its
  input.
- **Tests:** the Tests navigator lists them by module and case (in a
  workspace, by member first), filters by name, tag or failed, runs one, the
  failed or all, and shows results as they come. Product ▸ Test also runs
  this file, the test under the caret (⌥⌘U), what changed, or with coverage.
- **A failed test** is shown in the editor, under the line where it
  failed: why, a comparison's two values one above the other with what
  differs marked, Compare with Snapshot for a snapshot that differs (in the
  diff view), Run Again with the seed a property test failed with, and what
  the test printed. × hides it until the next run.
- **Past runs:** each run of tests in the Reports navigator unfolds into its
  tests, the failed first; choose one to see its failure as it was then.
- **Code coverage:** a report by member (in a workspace), folder and file,
  missing the most first, and by the lines in the editor.
- **Benchmarks** (⌥⌘B): run, compared with a branch, a commit or a kept
  baseline, in the Benchmarks window with charts and `sable bench`'s verdict.
- **Fuzzing:** the fuzz targets are in the Tests navigator, after the
  benchmarks, with what fails in each: ▶ fuzzes one or replays a failure, and
  the secondary button has the rest. Product ▸ Fuzz ▸ Fuzzing Results… has
  each target's last run, how long and in how many processes the next one
  goes, and Coverage, which shows in the editor what its inputs run and miss.
  Inputs are deleted only after asking.
- **Profiler** (⌘I, Product ▸ Profile): runs the scheme's program and records
  where its time goes, for 2 seconds to a minute; Stop ends it sooner and
  keeps what it has. The flame graph has each
  function as wide as its share of the time, under who called it: press one to
  see it alone, and one above it to go back out. Calls has the same as a tree,
  Functions as a list, and beside them are the lines of the function pressed,
  each with its share; press a line to open it. Events has what the program
  wrote with an `EventSource` on a time line. A program is recorded as it is
  built, so choose a release profile in the scheme to see what users get.
- **Recordings** are kept, and are listed in the Reports navigator. Any other
  program that was started with `SABLE_DIAGNOSTICS=1` can be recorded too:
  choose it at the top of the Profiler (Product ▸ Profiler…).
- **Memory** (⇧⌘I, Product ▸ Profile Memory): the heap by type, what keeps the
  most alive and the way to it, and the tasks with the calls they are in.
  Press a heading to sort by it. To find a leak, press Mark, let the program
  go on, and press Refresh: each type says how many more there are. The two
  buttons at the end open a dump and save one; a `.sabledump` in the project
  opens with a double click.
- **Gauges:** while a program runs, debugged or not, the Debug navigator has
  its processor time and memory. Of a Sable program it also has how many
  objects and tasks are alive.
- **Compiled code** (Product ▸ Compiled Code): the SIL, LLVM IR or assembly
  of the function under the caret; of a test, its SIL or assembly.
- **Archive** (Product ▸ Archive…): builds the scheme's program for release,
  for the destination chosen, and keeps it with its version, commit, date and
  your notes. Type another version to have it set in `package.sb`; tick the
  tag to have that committed and tagged (nothing is pushed). For crashes read
  by line, have `package.sb` say `profiles: [.release(debug: true)]`.
- **The Organizer** (Window ▸ Organizer): the archives by program, newest
  first. **Export…** makes one what its system opens: an app in a disk image
  for macOS, a tarball with a desktop file for Linux, a zip for Windows; its
  name, icon and the files put in it are kept with the scheme. **Icon** has
  the pictures of the project's `icon` and `icons` folders (and of the same in
  `assets`), and the folder beside it takes any other. **Files** and
  **Libraries** are lists: + adds one, − takes out the one chosen. Libraries
  are the C libraries the program opens as it runs, SDL's for example: each
  goes in the exports of its own system, where the program finds it, and is
  signed with the app. An app is
  signed with an identity of your keychain and notarised with a profile of
  `xcrun notarytool store-credentials`; without one it opens on your Mac alone.
- **Crashes** (Window ▸ Crashes, on a Mac): the system's crash reports of your
  programs, grouped by where they were. One of an archived build has each
  call's file and line: press it to open the file there.
- **Packages** (Product ▸ Packages…): what your project depends on. **Check for
  Updates** says beside each what is newer, and whether its requirement allows
  it; **Update…** lists what would change and asks before it does. **Add**
  searches the registry, or takes a git repository's URL, at a tag, branch or
  commit, or a folder on disk. A dependency that cannot be found says why at
  its row. **Use a Folder…** reads one from your own copy for a while, to
  change both together; **Swap Back** puts the line in `package.sb` back as it
  was, at the newest version it allows. **Vendor Packages** copies the registry's into `vendor/`, to build with
  no network.
- **Dependencies** in the project navigator, at the end of each package, has
  each one's source to look through. It is read-only, but for a folder of your
  own.
- **Programs and tools:** Installed Programs… lists what is in `~/.sable/bin`,
  and installs another from the registry or a folder. **Tools** lists the
  programs `tools:` in your manifest names: type arguments and press Run, and
  what it says is in the console.
- New Package is ⇧⌘N; workspaces (`workspace.sb`) open as one project.
- **Toolchains** (Window ▸ Toolchains…): the newest Sable versions there are
  to install, and any other by its number; pin and remove them; Linux
  sysroots, and the build cache.
- **Documentation** (⇧⌘0): the standard library, your project and every package
  it depends on, in a window of its own, at the versions the project uses and
  without a network. Search by name (`signal.peek`) or by what the text says;
  go back and forward, and bookmark pages. In the editor, ⌥-double-click a
  name, or press Show Documentation in its hover or in the Navigate menu, and
  its page opens. The first time, Den asks `sable doc` for each package, a few
  seconds each; after that only your own is read again. ⌃⇧⌘D writes your
  project's documentation as HTML and opens it in the browser.

### Debugging

Debug (⇧⌘R) builds the program and starts it under the debugger.

- **Breakpoints:** click beside a line number, or ⌘\. A click on one turns it
  off and on; Edit Breakpoint gives it a condition in Sable (`names.count > 2`),
  hits to ignore, a message to log instead of stopping, a thread, or a group.
  The Breakpoints navigator lists them.
- **Errors:** the switch at the top of the Breakpoints navigator stops where any
  error is thrown, caught or not, the standard library's too. The button under
  the list stops only at those of one type (`ParseError`). The error is shown
  at the line.
- **Stopped:** the line and why are shown in the editor, with what its names
  hold. The variables can be opened and changed; the console evaluates, and
  takes lldb's own commands after `lldb`.
- **Stepping:** over, into, out, to the caret's line, into one call of a
  line, or by an instruction.
- **Async calls:** where the program stops in a task, the Debug navigator
  lists under its stack who awaits that task, or spawned it, and who awaits
  them. Choose one to see the line it waits at and its variables there; they
  can be opened and watched, not changed.
- **Also:** a trap stops at your own line with its message; debug a test,
  attach to a running process, open a core dump; the disassembly and the
  memory at an address, each in a tab.

### Source Control

Den runs `git` itself, so your settings, hooks, signing and credentials work
as they do in a terminal. Every git command Den runs, and what git said, is in
the console.

- **Changes:** what is in conflict, staged, not staged and untracked; stage,
  unstage and discard each; compare a file in the editor (editable on the
  right); write the message and Commit, or Commit and Push. ⌘-click picks
  several files and ⇧-click all up to one: a button on any of them then acts
  on them all.
- **Some lines only:** select them, in the editor or on the right of a
  comparison, and Source Control ▸ Stage Selected Lines. With nothing selected
  it is the caret's line.
- **Comparing:** Compare File, or All, with Branch or Commit… takes a branch,
  a tag, one of the last commits, or a commit you type. All lists the files
  that differ in the navigator, each to compare. Inline, over a comparison,
  shows it as one text; Side by Side goes back.
- **Conflicts:** press a file under Conflicts to merge it: this branch's
  version and the other's side by side, the result under them. What only one
  side changed is taken by itself. For each conflict, press the box by its
  lines on either side to take that side, or both sides, one after the other;
  or type in the result. Mark Resolved writes the file and stages it. ⌘S
  writes what you have so far, and you can go on with it later. Open as Text
  shows the file with git's markers.
- **Pull and push** from the toolbar: beside the branch, a blue ↓ has how
  many commits there are to pull and a green ↑ how many to push; press either to do it.
  They are as of the last fetch: Settings ▸ Source Control can have Den fetch
  by itself.
- **History:** the commits and their lanes, of the branch together with its
  branch on the remote, or of every branch, yours and the remotes', filtered.
  ↑ marks a commit not pushed yet, ↓ one not pulled; over the list is how far
  the two are apart, and Fetch. `origin & main` is a branch that is the same
  in both places, `topic ↑2 ↓1` one that is not. Also a commit's files, each
  compared with the commit before, and a file's or a selection's history.
- **Everything else** in the Source Control menu: pull, push and fetch;
  branches, merge and rebase (said first what they do); stashes, each to look
  at file by file; tags, to push and delete too, here or on a remote;
  worktrees; remotes; submodules; cherry-pick, revert and reset. A merge or
  rebase under way has Continue, Skip and Abort. A pull that finds new commits
  on both sides asks whether to merge or rebase; Settings ▸ Source Control ▸
  Pull by answers for good.
- **Undo Last Commit, Merge or Reset…** in the same menu moves the branch
  back to where it was before its last commit, amend, merge, pull, rebase,
  cherry-pick, revert or reset. Den says first which commits leave the
  branch and which files change. An undone commit's changes are staged
  again; undoing twice brings back what was undone.
- **Several repositories** in one project (a submodule, a nested clone): the
  navigator shows one at a time, and you choose which.

Nothing that loses work happens without asking, and Den says how to get back
what can be got back.

**GitHub:** where the remote is on GitHub, the toolbar shows the branch's pull
request and how its checks went. The Checks window lists the runs, jobs, steps
and logs, and reruns or cancels them; a failed job's errors become issues.
When the checks end, the system shows a notification, and a click on it opens
the Checks window; on a Mac that takes Den as an application (`Den.app`).
Create Pull Request, Open on GitHub and Copy Link to Line are in the menu. Sign
in through `gh`, or with a token kept in the system's keychain.

### Notebooks and scratch files

- **Notebooks** (File ▸ New Notebook): a `.sbnb` file of Sable and Markdown
  cells, run with [SableLang/Notebook](https://github.com/SableLang/Notebook)'s
  `show` and `plot`. Under each cell: what it printed, charts, and data frames
  as tables you can page through. ⇧↩ runs through the chosen cell, ⇧⌘↩ the
  whole notebook.
- **Scratch files** (File ▸ New Scratch File, kept in `~/.den/scratches`):
  Run Scratch File (⇧⌘↩) sends each entry to the REPL with your package's
  modules, and shows what each gave at the end of its line.
- **The REPL**, in the debug area: `sable repl` with your package's modules.

### The terminal

⌃` shows the terminal, a tab of the debug area, and types into it; ⌃` again
goes back to the editor. It runs your own login shell in the project's folder,
on macOS and Linux, started the first time you show it.

- **Keys:** everything but ⌘ is the shell's, so ⌃C, ⌃D and ⌃Z do what they do
  in any terminal. ⌘C and ⌘V copy and paste (Ctrl+Shift+C and Ctrl+Shift+V on
  Linux), ⌘F finds, and ⌘K clears it. Pasting several lines asks first where
  each would be run as it comes.
- **The mouse:** drag to select, double-click for a word, and hold ⌥ for a
  box. ⌘-click opens a web address. The last 10,000 lines can be scrolled back
  to.
- When the shell ends, the terminal says so, and Enter starts another. Closing
  the project or Den asks first if something is still running in it.

### HTTP requests

Try a service's endpoints without leaving for Postman or `curl`. Requests are
text in `.http` files, the format Rider, Visual Studio and VS Code share, so
they are kept and reviewed with the project. File ▸ New HTTP Request File makes
one:

```http
@host = http://localhost:8080

### Sign in
POST {{host}}/login
Content-Type: application/json

{ "name": "me", "password": "{{password}}" }

### The orders
GET {{host}}/orders?page=1
Authorization: Bearer {{token}}
```

- **Send** one by the mark beside it, or ⇧⌘⏎ with the caret in it. Nothing is
  sent until you do, and Stop ends one that takes too long.
- **The answer** is beside the file: status, time and size, the body (JSON
  indented, pictures drawn), its header fields, and the last five answers under
  History. Timing has where the time went: finding the address, connecting,
  waiting for the service, reading the body. Save As… saves the body, up to
  32 MB of it.
- **Send a file:** write `< ./photo.png` as the body, with the file's path from
  the `.http` file's folder. `<@ ./order.json` puts the variables in the file's
  text first.
- **Send a form with files** as Rider and VS Code write one, a file's line in
  the place of its value:

  ```http
  POST {{host}}/photos
  Content-Type: multipart/form-data; boundary=part

  --part
  Content-Disposition: form-data; name="title"

  The sea
  --part
  Content-Disposition: form-data; name="photo"; filename="sea.png"
  Content-Type: image/png

  < ./sea.png
  --part--
  ```

- **Values made as you send:** `{{$uuid}}`, `{{$timestamp}}` (or
  `{{$timestamp -1 d}}`), `{{$isoTimestamp}}`, `{{$datetime rfc1123}}`,
  `{{$randomInt 1 10}}`, `{{$random.alphanumeric(8)}}`, `{{$random.email}}` and
  others of Rider's and VS Code's. With `@id = {{$uuid}}`, `{{id}}` is the same
  all through a request.
- **Go between requests** by the last step of the jump bar.
- **A form in place of the text:** press Request over the answer for the request
  the caret is in: its method and address, parameters, authorization, header
  fields and body. What you change is written into the file as you press Enter or
  leave a field, and undone in the editor as any edit is.
- **Your service's own endpoints:** Editor ▸ Add Request for an Endpoint… lists
  them from its OpenAPI 3 or Swagger 2 description, and writes the request for
  the one you choose, with a body to fill in. The description is a file of the
  project's with `openapi` or `swagger` in its name (JSON or YAML), read with
  the files it refers to, or the running service's own, which a `Sable.Web`
  service has with `mapOpenApi`.
- **`curl` commands:** Editor ▸ Paste curl Command as Request takes one from a
  browser or a manual. Editor ▸ Copy Request as curl makes one for a macOS or
  Linux shell, with your private values left as `{{name}}`; the command below it
  puts them in. Files (`-d @file`) and forms (`-F`) go both ways; their paths
  are from the `.http` file's folder.
- **Environments** give `{{name}}` its value: press the globe over the answer
  to choose one, such as `dev` or `staging`, or to edit its variables. What
  everyone may see goes in `http-client.env.json`; passwords and tokens go in
  `http-client.private.env.json`, which Den offers to keep out of git. A
  variable the file itself declares comes first. A name with no value stops the
  request, and says which.
- **Secrets** from the private file, credentials and cookies are taken out of
  the history. What a service itself sends back, such as a new token in a body,
  is kept there with the answer.
- **A redirect to another host** is shown, not followed, so that a token is not
  sent there.
- **A test server's own certificate** is taken where the private file says so
  for an environment: `"SSLConfiguration": { "verifyHostCertificate": false }`.
  Den shows a warning while it is chosen.

What a file has that Den does not do, such as a script, is said at its line.

### Settings

Settings (⌘,) has a page for each part of Den, with a search across them.
⌘+ and ⌘− change the editor's font size. Beside the looks and the editor:

- **Appearance** has the code's colours too. **Copy** makes a theme of your
  own from the one shown: press a colour, then choose another in the colour
  picker, its last strip for how far it lets what is under it through, or type
  it (`#rrggbb`), and the editor follows at once; Reset gives it Den's own
  colour again. Import… and Export… take a theme from a file and write it to one. A
  theme is for light or for dark, and you choose one for each. **Interface
  size** draws all of Den larger or smaller, from 70 to 200 hundredths; View ▸
  Interface Size changes it a step at a time.
- **Saving:** besides formatting and tidying, the line endings a file is
  written with: those it has, or always LF or CRLF.
- **Completion and Help:** whether the list opens as you type or only with
  ⌃Space, whether it has snippets, and which help comes by itself.
- **Build and Run:** saving first, what opens as something starts or fails,
  and builds that fail on a compiler's warning (not on a lint's) or on a
  change to `sable.lock`.
- **Source Control:** the marks of changed lines and of who changed them, how
  a pull is made, how long the history is, and fetching by itself, which is
  off to begin with.
- **Accounts:** who is signed in to GitHub, signing in and out, and your
  Enterprise hosts.
- **Toolchains** opens the Toolchains window, and **Advanced** has how much
  the console and the reports keep.

Settings come in layers, each over the one before:

1. Den's defaults;
2. **yours**, in `~/.den/settings`, for every project;
3. yours **for one language**, under a `[sable]` (or `[markdown]`, `[axml]`, …)
   line in the same file;
4. what the project's **`.editorconfig`** says: indentation, trailing spaces,
   the final newline, line endings, the encoding and the line length;
5. **the project's**, in `.den/settings`, which you can commit so everyone
   working on it gets them;
6. the project's for one language.

A project, a language and `.editorconfig` set only what belongs to the file:
indentation, brackets, rulers, and what happens on save. The font, the theme,
Vim's keys and the rest are each person's own. With a project open, the
Settings window switches between **You** and **This Project**, and says where
a setting in force for the file shown comes from.

Both files are plain text, read again when you change them by hand.

Settings ▸ Key Bindings changes a command's keys, and chooses whose keys they
start from: Xcode's, Rider's or VS Code's. Your own stay over them. Key
bindings are in `~/.den/keys.yaml`; with a slip in it, the console says where,
and Den leaves the file alone until you put it right.

## Where Den keeps things

| Where | What |
|---|---|
| `~/.den/settings`, `~/.den/keys.yaml` | your settings and key bindings |
| `~/.den/recents.json` | the projects you opened, with their open files, folders, folds, panels and window |
| `~/.den/requests.json` | the last answers of your HTTP requests, without your secrets, and the environment chosen in each project |
| `~/.den/snippets/`, `~/.den/templates/` | your snippets and file templates, one file each |
| `~/.den/themes/` | your editor themes, one file each |
| `~/.den/scratches/` | scratch files |
| `archives` in Den's data folder (`~/Library/Application Support/SableLang/Den` on a Mac) | the programs you archived |
| `.den/settings`, `.den/words.txt`, `.den/snippets/`, `.den/templates/` in a project | the project's settings, words for the spell check, snippets and file templates, to commit |
| `target/den/`, `target/notebook/` in a project | the REPL's history and the notebooks' packages |

## Command line

**Install Command Line Tool…**, in the Den menu (Help on Linux and Windows),
puts `den` in `/usr/local/bin`, or in `~/.local/bin` where that cannot be
written to, and says so if your shell may not look there. Then, in a terminal:

```bash
den .                      # this folder
den src/lib.sb:12:3        # a file, at a line and column
git log | den -            # what is piped, as an unsaved tab
den --diff old.sb new.sb   # two files side by side
```

They open in the Den that has the project open, or in a new one. A file that
does not exist yet is made when you save it. A link does the same as a file
and its line: `den "den://open?file=/path/a.sb&line=12"`.

With `--wait`, `den` returns once you close the tab, which is what git needs to
have you write commit messages and rebases in Den:

```bash
git config --global core.editor "den --wait"
```

Save the message (⌘S) and close its tab (⌘W). For `git difftool` and
`git mergetool`:

```bash
git config --global diff.tool den
git config --global difftool.den.cmd 'den --wait --diff "$LOCAL" "$REMOTE"'
git config --global merge.tool den
git config --global mergetool.den.cmd 'den --merge "$BASE" "$LOCAL" "$REMOTE" "$MERGED"'
git config --global mergetool.den.trustExitCode true
```

A merge is done when you press Mark Resolved, or save it with no conflict left;
closing its tab before that tells git it was not resolved.

You can also drop files on a project's window: a file opens in a tab, a folder
in a window of its own.

### Options

These run Den in the terminal itself, whatever else is running:

```bash
sable run --release -- <folder> [options]
```

- `--foreground`: run it here, with none of the options below.
- `--open <file>[:line[:column]]`: a file to open, at a place.
- `--theme dark|light|system`: the appearance for this run.
- `--navigator <name>`: the navigator to start on (`project`, `find`,
  `issues`, …).
- `--do <commands>`: commands to run once the window is open, by their ids,
  with commas between (`build`, `test`, …); `@120x80` points there, `!120x80`
  presses there (`!Right+120x80` with the right button, `!Alt+120x80` with ⌥
  held), `!120x80>200x80` drags, `+120x80>/a/file` drops a file there from
  outside, `~text` types, `^Ctrl+S` presses keys and `%20` waits twenty seconds.
- `--hot-reload`: read Den's own markup and stylesheets again as they are
  saved, for working on Den.
- `--ui-capture <folder> --ui-frames N --ui-size WxH`: draw with no window and
  write the last frame as `frame.png`.

## Not there yet

Each has an issue with what it will take.

- **The window:** the History inspector.
- **Editor:** split editors and Open to the Side
  ([#87](https://github.com/SableLang/Den/issues/87)); in Vim's keys, macros, marks and visual block.
- **Refactoring** ([#84](https://github.com/SableLang/Den/issues/84)): Safe
  Delete, moving a declaration to another module or by dragging it in the
  structure, Move Type from the navigator, generating a test, and refactoring
  in Anbu's markup. Taking out a function's only parameter while its body
  still reads it fails with an unhelpful message
  ([Rikarin/Sable#6517](https://github.com/Rikarin/Sable/issues/6517)).
- **Anbu markup** ([#92](https://github.com/SableLang/Den/issues/92)): in an
  `@code` block or an expression, what the editor knows is names, not types:
  no errors, no hover and no completion of members
  ([Rikarin/Sable#6498](https://github.com/Rikarin/Sable/issues/6498)). Not
  underlined either: an attribute an element does not have, a handler `@code`
  does not have, a class no stylesheet styles, a rule nothing matches, and an
  icon's name mistyped
  ([Anbu#4078](https://github.com/SableLang/Anbu/issues/4078)).
- **Canvas:** both appearances or several sizes side by side, and
  selecting an element in the preview, are still to come
  ([#167](https://github.com/SableLang/Den/issues/167)), as is editing
  attributes in the inspector
  ([#93](https://github.com/SableLang/Den/issues/93)).
- **Diagrams** ([#102](https://github.com/SableLang/Den/issues/102)): a
  type's members, call graphs, dragging nodes, and a diagram of the code
  you pick.
- **Documentation** ([#96](https://github.com/SableLang/Den/issues/96)): the
  members of arrays, which `sable doc` leaves out
  ([Rikarin/Sable#1791](https://github.com/Rikarin/Sable/issues/1791)); guides,
  such as Sable's book; running an example; and your comments redrawn as you
  write them.
- **Snippets:** dragging one into the editor
  ([#156](https://github.com/SableLang/Den/issues/156)).
- **More of the terminal** ([#13](https://github.com/SableLang/Den/issues/13)):
  several at once and side by side, ⌘-click on a file's path, Open in
  Terminal, its settings, and Windows, which has none yet
  ([#247](https://github.com/SableLang/Den/issues/247)). A run's program has
  no terminal of its own, only the console. Emoji are blank or a box, there and
  in the editor ([Anbu#1923](https://github.com/SableLang/Anbu/issues/1923)).
- **Projects:** more than one project open at a time, each in its window
  ([#87](https://github.com/SableLang/Den/issues/87)).
- **Schemes** ([#101](https://github.com/SableLang/Den/issues/101)):
  running in a terminal, arguments asked for at each run, and restarting as
  files are saved.
- **Archives** ([#105](https://github.com/SableLang/Den/issues/105)): an
  AppImage, and a Windows installer and signing, which wait for
  [Rikarin/Sable#2006](https://github.com/Rikarin/Sable/issues/2006); a
  trap's message in a crash report
  ([Rikarin/Sable#2008](https://github.com/Rikarin/Sable/issues/2008)); and
  the crashes of Linux and Windows.
- **Building and testing:** running on a destination other than this
  computer.
- **Profiler:** on Windows, the lines of a function, other programs than
  Den's, and keeping what was recorded when it is stopped early
  ([#254](https://github.com/SableLang/Den/issues/254)). It was tried on
  macOS only ([#255](https://github.com/SableLang/Den/issues/255)).
- **Debugging:** debugging on Linux and Windows
  ([#11](https://github.com/SableLang/Den/issues/11)).
- **Source Control:** what is left for several repositories
  ([#127](https://github.com/SableLang/Den/issues/127)); pull requests and
  issues of their own ([#25](https://github.com/SableLang/Den/issues/25)).
- **Files that are not code** ([#95](https://github.com/SableLang/Den/issues/95)):
  a PDF's pages; a picture compared with its last commit; pictures from the
  web in a Markdown preview, whose words are shown instead.
- **Compiled code:** the LLVM IR of a test, which `sable` does not print by
  name ([Rikarin/Sable#6306](https://github.com/Rikarin/Sable/issues/6306)).
- **HTTP requests** ([#234](https://github.com/SableLang/Den/issues/234)):
  `{{$processEnv}}` and `{{$dotenv}}`, dates in a pattern of your own, and the
  other files of a description a running service has. Scripts, WebSocket and
  gRPC are not planned.
- **Den in the system** ([#100](https://github.com/SableLang/Den/issues/100)):
  Open With Den in the Finder and other file managers, folders dropped on its
  icon, and `den://` links pressed in a browser, which wait on Den being an
  installed application ([#104](https://github.com/SableLang/Den/issues/104)).
- **Notebooks:** completion and errors in a cell, as the language server does
  not read `.sbnb` files; a run reuses nothing from the one before; pictures
  other than SVG, and export.
- **Settings:** more accounts than GitHub's
  ([#25](https://github.com/SableLang/Den/issues/25)); import from VS Code
  ([#147](https://github.com/SableLang/Den/issues/147)),
  and a language's
  settings in the window ([#151](https://github.com/SableLang/Den/issues/151)).

## Working on Den

[CONTRIBUTING.md](CONTRIBUTING.md) has how Den is put together, its modules,
and the commands to check and test it.
