# SW development

## Tools
* [KDiff3](https://download.kde.org/stable/kdiff3/?C=M;O=D)
    * File comparisons + up to 3-way merges
    * (Dark) [Dracula Theme](https://draculatheme.com/kdiff3)
* Meld
    * File comparisons + up to 3-way merges
* [ReText](https://github.com/retext-project/retext) (`pip3 install pyqt5 markups markdown docutils pyenchant ReText`)
    * **Meanwhile VS Code offers better markdown support** (very unfortunate for this great project)
    * Advanced markdown editing, pdf export, ...
    * All extensions: `extra,abbr,attr_list,def_list,fenced_code,footnotes,tables,smart_strong,admonition,codehilite,headerid,meta,nl2br,sane_lists,smarty,toc,wikilinks`
* [csvtomd](https://github.com/mplewis/csvtomd) (`pip3 install csvtomd`)
    * CSV Table to markdown table conversion (`csvtomd -d ";" ./mytable.csv`)

## General
* [Microsoft Visual Studio Code](https://code.visualstudio.com/docs/setup/linux)
    * `sudo snap install --classic code # or code-insiders`
    * `sudo pacman -S code`
    * Interesting Extensions
        * `Peacock`: Colour your top bar and status bar to identify windows quicker
            * `Id: johnpapa.vscode-peacock`
        * Markdown
            * `Markdown All in One`: Fancy Markdown features
                * `Id: yzhang.markdown-all-in-one`
            * `Markdown Table`: Edit Markdown tables more easily
                * `Id: TakumiI.markdowntable`
            * `Paste image`: Paste images directly in Markdown
                * `Id: mushan.vscode-paste-image`
            * `Markdown Preview Mermaid Support`: Show Mermaid diagrams in Markdown
                * `Id: bierner.markdown-mermaid`
            * `Image preview`: Images previews on hover
                * `Id: kisstkondoros.vscode-gutter-preview`
        * `Gremlins tracker for Visual Studio Code`: Warns for nasty similar looking characters and else
            * `Id: nhoizey.gremlins`
        * `Todo Tree`: List TODO/FIMXE/... comments in a pane
            * `Id: Gruntfuggly.todo-tree`
        * Asciiflow2: Draw ASCII diagrams in VSCode
            * `Id: zenghongtu.vscode-asciiflow2`
        * AI
            * `Claude Code for VS Code`: Claude integration in VSCode
                * `Id: Anthropic.claude-code`
        * cpp
            * `CMake Tools`: CMake integration
                * `Id: ms-vscode.cmake-tools`
            * `clangd`: clang integration
                * `Id: llvm-vs-code-extensions.vscode-clangd`
                * You need a generated `compile_commands.json` -> set either in:
                    * VS Code `settings.json`
                        ```json
                            "cmake.configureArgs": [
                                "-DCMAKE_EXPORT_COMPILE_COMMANDS=ON"
                            ]
                        ```
                    * Env var: `export CMAKE_EXPORT_COMPILE_COMMANDS=ON`
                    * CMake arg: `cmake -B build -DCMAKE_EXPORT_COMPILE_COMMANDS=ON`
* [Notepad++](https://notepad-plus-plus.org/downloads/)
    * [Notepad++ Dracula (dark) theme](https://github.com/dracula/notepad-plus-plus)
* Sublime Text

## Python
* PyCharm
    * IDE

## C/C++
* QtCreator
    * General purpose + Qt IDE

## Dart
* MS Visual Studio Code + Dart plugin
    * IDE with plugin

## R
* Jupyter Lab + R Kernel

## Embedded Development
* [Saleae logic analyser software](https://www.saleae.com/downloads/)
* [Fritzing](https://fritzing.org/)
    * Breadboard layouts, schematics, PCB layout, ...


## Misc
* [Convert curl to X (Python, Rust, Ansible, ...)](https://curlconverter.com/rust/)
