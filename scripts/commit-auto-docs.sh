#!/bin/bash -u

# Commit and push "docs/" - the site GitHub Pages serves - on the branch "auto-docs" (see "ensure-docs-worktree.sh").
# The branch is kept at a *single* commit: each run amends it and force-pushes, so that the regenerated HTMLs and
# PDFs never pile up in the repo's history (GitHub Pages needs only the latest version).
#
# It first rebuilds docs/bible-viewer.html (_BIBLE-VIEWER/build-bible-viewer.js), and then the HTML and PDF mirrors
# with their indexes (_RTL-EDITOR's rebuild-whole-html-folder) - and stops if either fails.
# Only the pages whose Markdown file is in git (tracked, or at least "git add"-ed) are published: the mirrors on disk
# hold a page and a PDF of every file, a private note never meant for git included - see find_private_pages().
# It then shows where things stand - the last commit, whether origin has it, what changed since, and how long ago
# an HTML or a PDF was last written (after the build above: the editor's server may still be printing) - and, when there
# is anything to push, asks before pushing it: one key - Y(es), N(o), or R(echeck), which shows it all again and
# asks again (to wait for the editor's server to finish writing, say).
#
# Usage: scripts/commit-auto-docs.sh [--yes|--no]     (from any folder - or the "COMMIT-AUTO-DOCS" run configuration)
#        --yes   push without asking (needed when there is no terminal to ask in)
#        --no    build and show where things stand - but commit nothing

ANSWER=ask
for arg in "$@" ; do
    case "$arg" in
        --yes|-y) ANSWER=yes ;;
        --no|-n) ANSWER=no ;;
        *) echo "Usage: $0 [--yes|--no]" >&2 ; exit 2 ;;
    esac
done

REPO_ROOT="$( cd "$( dirname "${BASH_SOURCE[0]}" )/.." && pwd )"

( set -x ; cd "$REPO_ROOT" ; git pull ) || exit $?

echo "Building docs/bible-viewer.html..."
"$REPO_ROOT/scripts/build-bible-viewer.sh" || { echo "The Bible viewer's build failed - nothing pushed." >&2 ; exit 1 ; }

echo "Making sure docs/ is in place..."
"$REPO_ROOT/scripts/ensure-docs-worktree.sh" || exit 1

# The HTML pages, the PDFs and their indexes - every one missing or out of date. The RTL editor's server does the
# same every 15 s, but it may not be running, or not have got to it yet - and then docs/index.html, say, would be
# committed without the bible-viewer.html just built.
echo "Building the HTML pages, the PDFs and their indexes (any missing or out of date)..."
( cd "$REPO_ROOT/_RTL-EDITOR" && npm run --silent rebuild-whole-html-folder ) \
    || { echo "The HTML/PDF mirrors' update failed - nothing pushed." >&2 ; exit 1 ; }
BUILT_AT=$( date +%s )      # whatever is written after it, is written by someone else - the editor's server

WORKTREE="$( dirname "$REPO_ROOT" )/$( basename "$REPO_ROOT" )-auto-docs"
cd "$WORKTREE" || exit 1

# ------------------------------------------------------------------------------------------------
# What is not to be published

TMP="$( mktemp -d )" || exit 1
trap 'rm -rf "$TMP"' EXIT

# Finds the pages and the PDFs whose Markdown file git does not track, and sets
#   PRIVATE_PAGES   all of them (but those that the branch's own .gitignore leaves out anyway), one a line
#   LEAVING         those of them that are published now, and so have to go
# and writes "$TMP/exclude", for git_docs() below. Stops if git cannot tell what is tracked - rather than guess.
find_private_pages() {
    # The paths of a file's page and PDF: as htmlPathFor() and pdfPathFor() in _RTL-EDITOR/src/html/html-mirror.ts say.
    git -C "$REPO_ROOT" ls-files -z > "$TMP/tracked" && [[ -s "$TMP/tracked" ]] \
        || { echo "Cannot list the files that git tracks in $REPO_ROOT - nothing pushed." >&2 ; exit 1 ; }
    tr '\0' '\n' < "$TMP/tracked" | LC_ALL=C awk '/\.md$/ {
        name = $0 ; sub(/.*\//, "", name)
        page = tolower(name) == "index.md" ? $0 : substr($0, 1, length($0) - 3)
        print "docs/_HTML-FROM-MD/" page ".html"
        print "docs/_PDF-FROM-MD/" page ".pdf"
    }' | LC_ALL=C sort -u > "$TMP/public"

    # The folders' indexes (index.html) belong to no file: they list only what is tracked (gitListing(), html-mirror.ts).
    pages() {
        git ls-files -z "$@" -- docs/_HTML-FROM-MD docs/_PDF-FROM-MD | tr '\0' '\n' \
            | grep '\.\(html\|pdf\)$' | grep -v '/index\.html$' | LC_ALL=C sort -u
    }
    pages --cached --others --exclude-standard | LC_ALL=C comm -23 - "$TMP/public" > "$TMP/private"
    pages --cached | LC_ALL=C comm -12 - "$TMP/private" > "$TMP/leaving"
    PRIVATE_PAGES="$( cat "$TMP/private" )"
    LEAVING="$( cat "$TMP/leaving" )"

    # What the user's own global excludes say (this file takes their place), and each private page by its full path.
    local own
    own="$( git config --path core.excludesFile || echo "${XDG_CONFIG_HOME:-$HOME/.config}/git/ignore" )"
    { cat "$own" 2>/dev/null ; echo ; sed -e 's/[][\\*?]/\\&/g' -e 's#^#/#' "$TMP/private" ; } > "$TMP/exclude"
}

# git in docs/'s worktree, blind to the private pages it does not hold yet.
git_docs() { git -c core.excludesFile="$TMP/exclude" "$@" ; }

# ------------------------------------------------------------------------------------------------
# Where things stand

# "3 min 12 s" for a number of seconds.
duration() {
    local s=$1
    if (( s < 60 )) ; then echo "${s} s"
    elif (( s < 3600 )) ; then echo "$(( s / 60 )) min $(( s % 60 )) s"
    elif (( s < 86400 )) ; then echo "$(( s / 3600 )) h $(( s % 3600 / 60 )) min"
    else echo "$(( s / 86400 )) days $(( s % 86400 / 3600 )) h"
    fi
}

# Every HTML and PDF file under docs/, as "<mtime in seconds> <path>" - BSD stat (macOS) or GNU (Linux).
html_and_pdf_mtimes() {
    if stat -f %m / >/dev/null 2>&1 ; then
        find docs -type f \( -name '*.html' -o -name '*.pdf' \) -exec stat -f '%m %N' {} +
    else
        find docs -type f \( -name '*.html' -o -name '*.pdf' \) -exec stat -c '%Y %n' {} +
    fi
}

# Shows where docs/ stands - and sets HEAD_COMMIT, ORIGIN_COMMIT and CHANGES (and what find_private_pages() sets) for
# what follows.
show_state() {
    find_private_pages
    echo "docs/ - the worktree $WORKTREE, branch auto-docs"

    # What origin has - fetched now, as another machine may have pushed meanwhile.
    git fetch --quiet origin auto-docs 2>/dev/null || echo "  (could not fetch origin - what it has may be out of date)"
    HEAD_COMMIT="$( git rev-parse --verify --quiet HEAD )"
    ORIGIN_COMMIT="$( git rev-parse --verify --quiet origin/auto-docs )"
    if [[ -n "$HEAD_COMMIT" ]] ; then
        echo "  Last commit:  $( git log -1 --format='%h, %cd (%cr)' --date='format:%Y-%m-%d %H:%M' )"
    else
        echo "  Last commit:  none yet"
    fi
    if [[ -z "$ORIGIN_COMMIT" ]] ; then
        echo "  On origin:    nothing yet"
    elif [[ "$HEAD_COMMIT" == "$ORIGIN_COMMIT" ]] ; then
        echo "  On origin:    the same commit - pushed"
    else
        echo "  On origin:    a different commit, $( git log -1 --format='%h, %cd (%cr)' --date='format:%Y-%m-%d %H:%M' "$ORIGIN_COMMIT" ) - NOT in step"
    fi

    # What changed since the last commit, by kind of change and of file.
    CHANGES="$( git_docs status --porcelain --untracked-files=all )"
    if [[ -n "$CHANGES" ]] ; then
        count() { grep -c "$1" <<< "$CHANGES" ; }
        echo "  Changed since: $( wc -l <<< "$CHANGES" | tr -d ' ' ) files" \
             "- $( count '^??' ) new, $( count '^ *M' ) modified, $( count '^ *D' ) deleted;" \
             "$( count '\.html"\?$' ) HTML, $( count '\.pdf"\?$' ) PDF, $( grep -vc '\.\(html\|pdf\)"\?$' <<< "$CHANGES" ) other"
    else
        echo "  Changed since: nothing"
    fi

    if [[ -n "$PRIVATE_PAGES" ]] ; then
        echo "  Kept private: $( wc -l <<< "$PRIVATE_PAGES" | tr -d ' ' ) files - their Markdown is not in git (\"git add\" it to publish it):"
        sed 's/^/                /' <<< "$PRIVATE_PAGES"
    fi
    [[ -n "$LEAVING" ]] && echo "  To be removed from the site: $( wc -l <<< "$LEAVING" | tr -d ' ' ) of these, published until now"

    # How long ago an HTML or a PDF was last written - if after the build above, the editor's server is at it.
    NEWEST="$( html_and_pdf_mtimes | sort -n | tail -1 )"
    if [[ -n "$NEWEST" ]] ; then
        AGE=$(( $( date +%s ) - ${NEWEST%% *} ))
        echo "  Last written: $( duration $AGE ) ago - ${NEWEST#* }"
        (( ${NEWEST%% *} > BUILT_AT )) && echo "                (after this script's build: the RTL editor's server may still be writing - pushing now may push half of it)"
    fi
}

show_state

# ------------------------------------------------------------------------------------------------
# Push - if there is anything to push, and the answer is yes

nothing_to_push() {
    [[ -z "$CHANGES" && -z "$LEAVING" && ( -z "$HEAD_COMMIT" || "$HEAD_COMMIT" == "$ORIGIN_COMMIT" ) ]]
}
if nothing_to_push ; then
    echo "Nothing to push: docs/ is as committed, and origin has it."
    exit 0
fi
if [[ $ANSWER == no ]] ; then
    echo "--no: nothing committed."
    exit 0
fi

if [[ $ANSWER == ask ]] ; then
    if ! { exec 3</dev/tty ; } 2>/dev/null ; then
        echo "No terminal to ask in - run it with --yes to push." >&2
        exit 1
    fi
    while true ; do
        echo
        printf "Commit and push it? [Yes/No/Recheck] "
        # One key, no Enter; any other key is not an answer, and is asked again.
        while read -r -s -n 1 -u 3 key ; do
            [[ "$key" =~ ^[YyNnRr]$ ]] && break
        done
        case "$key" in
            [Yy]) echo "Yes" ; break ;;
            [Nn]) echo "No" ; echo "Nothing pushed." ; exit 0 ;;
            [Rr]) echo "Recheck" ; echo
                  show_state
                  if nothing_to_push ; then
                      echo "Nothing to push: docs/ is as committed, and origin has it."
                      exit 0
                  fi ;;
            *) echo ; echo "No answer - nothing pushed." ; exit 0 ;;     # the terminal closed
        esac
    done
    exec 3<&-
fi

MESSAGE="docs: the site GitHub Pages serves - the HTML/PDF mirrors and bible-viewer.html

Generated (by _RTL-EDITOR and _BIBLE-VIEWER), and kept at a single commit by scripts/commit-auto-docs.sh on main."
git_docs add -A || exit 1
if [[ -n "$LEAVING" ]] ; then
    # From the branch only - the files stay on disk, for the editor's print and HTML buttons.
    tr '\n' '\0' < "$TMP/leaving" | git --literal-pathspecs rm --cached --quiet --pathspec-from-file=- --pathspec-file-nul || exit 1
fi
if ! git diff --cached --quiet ; then
    git diff --cached --stat | tail -1
    if [[ -n "$HEAD_COMMIT" ]] ; then
        git commit --quiet --amend -m "$MESSAGE" || exit 1
    else
        git commit --quiet -m "$MESSAGE" || exit 1
    fi
fi

# --force-with-lease: refuse if origin's branch is not what this clone last saw (e.g. pushed from another machine).
git push --quiet --force-with-lease origin auto-docs || exit 1
echo "Pushed: $( git log --oneline -1 | cut -c1-60 ) - GitHub Pages will update in a minute or two."
