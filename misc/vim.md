# Vim
## Load/exit/save
* Exit: `:q`
    * If there are changes you want to discard - *exit without saving*: `:q!`
* Save: `:w`
    * Exit and save: `:wq`
* Reload: `:e` / `:edit` (reloads the current file)
    * `:e!`: discard current changes and reload


## Navigation
* Jump to
    * beginning of line: `^`
    * end of line: `$`
* Alternative to arrow keys ("`vim`"-way to navigate because you don't have to move your hand)
    * `h`: ←
    * `j`: ↓
    * `k`: ↑
    * `l`: →
* Move to next word: `w` (`W` after the whitespace) or `Shift` + `<arrow key>`
* Move to previous word: `b` (`B` before the whitespace)
* Move 1/2 page
    * up: `Ctrl/Control` + `u`
    * down: `Ctrl/Control` + `d`
* Move to beginning of file: `:0`
* Move to end of file: `:$`


## INSERT mode
Enter INSERT mode with:
* At current position of the cursor: `i`
* **After** the current position of the cursor: `a`

Exit: `ESC`


## General purpose commands
* Repeat last command: `.`
* Delete character (in normal mode): `x`
* Convert tabs to spaces: `:retab` (note that the `.vimrc` option `expandtab` does not apply for existing tabs)

### Line numbers:
* Absolute numbers: `:set number` (or: `:set nu`)
* Relative numbers: `:set relativenumber` (or `:set rnu`)
* Hybrid mode (relative and current line is absolute): `:set number relativenumber` (or: `:set nu rnu`)
* Disable with `:set nonu nornu` or `:set nonumber norelativenumber` (absolut + relative = hybrid)

### Undo/Redo
* List changes: `:undolist`
* Undo: `u`
    * Undo last n changes: `2u` (undo last 2 changes)
* Redo: <kbd>Ctrl</kbd> + <kbd>r</kbd> (on Mac use <kbd>control</kbd> instead of <kbd>Ctrl</kbd>)

For more commands see: https://www.cyberciti.biz/faq/vim-undo/

### Line operations (cut/copy/paste)
* Cut line: `dd`
* Cut *n* lines: `ndd` (`3dd` to delete 3 lines)
* Cut until
    * beginning of line: `d^`
    * end of line: `d$`
* Yank/copy line: `yy`
* **All mentioned earlier for cut works for yank as well**
* Paste: `p` (*after* current position/line); `P` (*before* current position/line)
    * Paste, writes the buffers from cut or yank

### Character/word manipulation
* Cut word under cursor: `diw` (delete in word)
* Yank word under cursor: `yiw` (yank in word)

### Indentation
* Indent current line: `>>`
* Unindent current line: `<<`
* Indent multiple lines: `5>>` (indents 5 lines by one level)


## Search & Substitution
### Search
* Fwd: `/keyword`
* Bckw: `?keyword`
* Repeat (same direction): `n`
* Repeat (opposite direction): `N`

* Stop text highlighting from search: `:noh`

### Substitution
* Search/replace globally in file (-> `*`): `:%s/searchPattern/replacePattern/g`


## `~/.vimrc`
Useful options:
```bashrc
" Activate syntax highlighting
syntax on
" Set relative/absolute line numbers (here: hybrid mode = both)
set number relativenumber
" Disable with in vim session via `:set nonu nornu` or `:set nonumber norelativenumber`

" Set tab widths
set tabstop=4     " (ts) width (in spaces) that a <tab> is displayed as
set shiftwidth=4  " (sw) width (in spaces) used in each step of autoindent (aswell as << and >>)
" Replace tabs with spaces and set tab width
set expandtab     " (et) expand tabs to spaces (use :retab to redo entire file)

""" File specific indendation settings
" for yml files, 2 spaces
autocmd Filetype yml setlocal ts=2 sw=2 expandtab
autocmd Filetype yaml setlocal ts=2 sw=2 expandtab
" ts = number of spaces for tab
" sts = number of spaces for tab while editing
" sw = number of spaces for auto-indent
" -> https://vimdoc.sourceforge.net/htmldoc/quickref.html#option-list

" Compensate for typo `:Wq` instead of `:wq` ans silently do the right thing (-> save and exit)
cnoreabbrev <expr> Wq ((getcmdtype() is# ':' && getcmdline() is# 'W' && getcmdline() is# q)?('Wq'):('wq'))
```
