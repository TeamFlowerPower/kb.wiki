"""
Checks the file names in all directories and compares it against the file names mentioned in `_Sidebar.md` and shows the differences
"""

from pathlib import Path
import re

# Matches something like: `[SCout (aka pypiscout)](https://github.com/holzkohlengrill/SCout)` for an URL or `* [Gmailer](send_email)` for a file
RE_PATTERN_MARKDOWN_File_URL = re.compile(r"""
^.*
\[
(?P<display_name>.+?)
\]
\(
(?P<url>http[s]*.+)*
(?P<file>.+)*
\)
.*$
""", re.X)


class PatternMarkdownFileUrl:
    display_name = "display_name"
    url = "url"
    file = "file"


def getAllRelevantFiles() -> list:
    # Filters:
    # * Ignore hidden files/directories
    # * Include only markdown files

    relevantFiles = list(Path(".").rglob(r"[!.]*.md"))
    relevantFiles = [file for file in relevantFiles if str(file) not in ["_Footer.md", "_Sidebar.md", "Home.md"]]       # Exclude GitHub Wiki standard pages
    return relevantFiles


# Not used (yet)
# TODO: The Idea is that we create a structured file list so that we can compare it against the files in _Sidebar.md (should be easy using the html tags) and make suggestions where to add a file (MSc)
def structureFiles(inputFiles: list) -> dict:
    fileStruct: dict = {}
    for file in inputFiles:
        parent = file.parent

        # TODO: Write recursive function that adds the current parent to the fileStruct:dict and calls itself if len(file.parents) > 2 (MSc)
        if len(file.parents) > 2:
            print(f">>>>>>>>>>>>{str(file.parent)}")
        fileStruct.setdefault(str(parent), []).append(file)

    from pprint import pprint
    pprint(fileStruct)
    return fileStruct


def getSidebarfiles() -> dict:
    def extractFiles(fileContent: list) -> dict:
        """
        Extract from the markdown links all files and URLs
        We search for something like: `[SCout (aka pypiscout)](https://github.com/holzkohlengrill/SCout)` for an URL or `* [Gmailer](send_email)` for a file
        :param fileContent: [list] Content of the file
        :return: [{'URLs': {0: {'display_name': 'Home', 'uri': 'https://github.com/TeamFlowerPower/kb/wiki'}, ...}, 'files': {1: {'display_name': 'stg7 python snippets', 'uri': 'Unsorted-List-of-Python-Snippets'}, ...}]; numbers are line numbers
        """
        linenum = 0
        extractedFileAndMeta = {"URLs": {}, "files": {}}
        for line in fileContent:
            match = RE_PATTERN_MARKDOWN_File_URL.search(line)
            if match:
                displayName = match.group(PatternMarkdownFileUrl.display_name)
                url = match.group(PatternMarkdownFileUrl.url)
                file = match.group(PatternMarkdownFileUrl.file)

                if displayName:        # Should never fail (if it does the regex is incorrect)
                    if url:             # It's an URL
                        extractedFileAndMeta["URLs"][linenum] = {"display_name": displayName, "uri": url}
                    elif file:
                        extractedFileAndMeta["files"][linenum] = {"display_name": displayName, "uri": file}
                    else:
                        print(f"E: Error in RegEx!; either pattern for URL or file incorrect (line: {linenum}; `{line}`)")

                linenum += 1
        return extractedFileAndMeta

    with open("_Sidebar.md", mode="r") as fp:
        sidebarContent = fp.readlines()         # Short file; readlines() should not be expensive here
    return extractFiles(sidebarContent)


def compareSidebarFilesAgainstFiles(filteredFileList, sidebarFilesDict) -> tuple[list, list]:
    """
    Compare _Sidebar.md files against actual files
    :param filteredFileList: [WindowsPath('Becoming-a-Software-Engineer.md'), ...]
    :param sidebarFilesDict: [{'URLs': {0: {'display_name': 'Home', 'uri': 'https://github.com/TeamFlowerPower/kb/wiki'}, ...}, 'files': {1: {'display_name': 'stg7 python snippets', 'uri': 'Unsorted-List-of-Python-Snippets'}, ...}]; numbers are line numbers
    :return: [[:{'display_name': 'Coloured console output', 'uri': 'colours'}, ...] [misc/Misc.md, ...]] Difference of files with meta-data
    """
    sidebarFiles = [str(meta["uri"]) for line, meta in sidebarFilesDict["files"].items()]

    # Normalise and sort
    sidebarFilesSorted = sorted(sidebarFiles, key=str.lower)
    filteredFileListSorted = sorted([str(file.stem) for file in filteredFileList], key=str.lower)

    # Even though it's not relevant for including the file paths in GitHub we make a case-sensitive comparison to check for typos
    onlyInSidebarFiles = [file for file in sidebarFilesSorted if file not in filteredFileListSorted]
    onlyInMdFiles = [file for file in filteredFileListSorted if file not in sidebarFilesSorted]

    # Get meta-data for results
    onlyInSidebarFilesMeta = [[linenum, file] for linenum, file in sidebarFilesDict["files"].items() if str(file['uri']) in onlyInSidebarFiles]
    onlyInActualFilesMeta = [str(filepath.as_posix()) for filepath in filteredFileList if str(filepath.stem) in onlyInMdFiles]

    return onlyInSidebarFilesMeta, onlyInActualFilesMeta


def main() -> None:
    filteredFileList = getAllRelevantFiles()

    # Currently not used (see TO DO comment)
    # structFiles = structureFiles(filteredFileList)

    sidebarFiles = getSidebarfiles()

    # Print some statistics
    print("Found:")
    for uri_type in sidebarFiles:
        print(f"* {len(sidebarFiles[uri_type])} linked {uri_type}")
    print("in _Sidebar.md.")
    print()

    print(f"Found: {len(filteredFileList)} filtered *.md files in this repo.")
    print()

    onlyInSidebarFiles, onlyInFiles = compareSidebarFilesAgainstFiles(filteredFileList, sidebarFiles)
    print("Files only in _Sidebar.md:")
    onlyInSidebarCount = len([print(f"* Line {linenum} as: [{filemeta["display_name"]}]({filemeta["uri"]})") for linenum, filemeta in onlyInSidebarFiles])
    print("-- None --") if onlyInSidebarCount == 0 else None
    print()

    print("Only in actual .md files but NOT linked in _Sidebar.md:")
    onlyInFilescount = len([print(f"* {file}") for file in onlyInFiles])
    print("-- None --") if onlyInFilescount == 0 else None
    print()

    # Check multi-references
    print("URL reference repetitions in _Sidebar.md:")
    seen = set()
    urlMultiRefCount = len([print(f"URL reference repetition detected: {uriMeta["uri"]} @ line {linenum}") for linenum, uriMeta in sidebarFiles['URLs'].items() if uriMeta["uri"] in seen or seen.add(uriMeta["uri"])])
    print("-- None --") if urlMultiRefCount == 0 else None
    print()

    print("File reference repetitions in _Sidebar.md:")
    seen = set()
    fileMultiRefCount = len([print(f"* {uriMeta["uri"]} @ line {linenum}") for linenum, uriMeta in sidebarFiles['files'].items() if uriMeta["uri"] in seen or seen.add(uriMeta["uri"])])
    print("-- None --") if fileMultiRefCount == 0 else None
    print()


if __name__ == "__main__":
    main()
