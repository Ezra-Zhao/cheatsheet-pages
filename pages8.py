"""Expansion data for cheatsheet-pages batch 8: tar.

Same contract as batches 2-7: every code line below was transcribed verbatim
from tar-cheatsheet/CHEATSHEET.md and is re-verified against the
source by generate.py's verify_against_sources() on every build.
"""

REPOS8 = {
    "tar": {
        "name": "tar Cheatsheet",
        "repo_url": "https://github.com/Ezra-Zhao/tar-cheatsheet",
        "source": "tar-cheatsheet/CHEATSHEET.md",
        "card": "tar-cheatsheet.png",
        "card_alt": "tar Cheatsheet one-page card — 30 run-verified commands",
        "global_note": (
            "Commands run-verified on GNU tar 1.35 (Linux) against a fixture "
            "tree — nested directories, symlinks and hardlinks, a sparse "
            "file, files owned by another user. Placeholders follow the "
            "cheatsheet: project/ is a sample tree and archive.tar a sample "
            "archive; member names are stored exactly as spelled, so list "
            "before you extract. BSD tar (macOS) shares most flags, but the "
            "wildcard, incremental and exit-code details here are GNU tar "
            "as tested."
        ),
    },
}

PAGES8 = [
    {"repo": "tar", "slug": "create-archive",
     "title": "How to create a tar archive — tar -cvf",
     "scenario": "You want a directory packed into a single file, uncompressed — the plain container everything else builds on.",
     "code": """tar -cvf archive.tar project/    # c = create, v = verbose (names as stored), f = file""",
     "note": "Member names are stored exactly as you spell the operand: project/ stores project/, project/a.txt, … — and that spelling is what every later extraction must match. Plain tar does no compression; files are laid end to end with 512-byte headers."},
    {"repo": "tar", "slug": "gzip-archive",
     "title": "How to create a gzipped tar archive — tar -czvf (.tar.gz)",
     "scenario": "The everyday case: pack a directory and compress it with gzip in one command.",
     "code": """tar -czvf archive.tar.gz project/    # z = gzip; extract later with -xzvf, list with -tzvf""",
     "note": "The z pipes the archive through gzip on the way out (and back in on extraction or listing). Two consequences: a compressed archive is a stream — you cannot append to it, update it or delete from it later — and a listing that stops early is how corruption first shows up."},
    {"repo": "tar", "slug": "bzip2-xz-zstd-compression",
     "title": "How to compress a tar archive with bzip2, xz or zstd — -j, -J, --zstd",
     "scenario": "You want a smaller archive than gzip gives, or a faster one, and are picking the compressor letter.",
     "code": """tar -cjvf archive.tar.bz2 project/   # j = bzip2: smaller than gzip, slower
tar -cJvf archive.tar.xz project/    # J = xz: smallest of the three classics, slowest
tar --zstd -cvf archive.tar.zst project/   # zstd: fast — but shells out to the zstd program""",
     "note": "Verified live: j and J round-tripped; zstd did not — --zstd is not built into tar, it runs the external zstd program, and on a machine without it the create dies with \"zstd: not found\" / \"Child returned status 127\". Every compression letter is a promise that a program exists on both ends."},
    {"repo": "tar", "slug": "list-contents",
     "title": "How to list what's inside a tar archive — tar -tf / -tvf",
     "scenario": "Before extracting anything, you want the member names — or the full detail: modes, owners, sizes, dates.",
     "code": """tar -tf archive.tar        # member names, one per line — the scriptable form
tar -tvf archive.tar       # like ls -l: mode, owner, size, date, name per member""",
     "note": "tar has no search mode; the list is the search — tar -tf archive.tar | grep 'sub/notes.txt' tells you whether a member is in there and under what exact name. The verbose listing also tells you a symlink is a symlink (l in the first column) and a hardlink carries size 0 (h), before you extract anything."},
    {"repo": "tar", "slug": "compare-archive-with-filesystem",
     "title": "How to verify a tar archive against the files on disk — tar -df (--diff)",
     "scenario": "You want to know whether the tree on disk still matches the archive — content and metadata — without extracting it.",
     "code": """tar -df archive.tar          # a.k.a. --diff / --compare; run from where the members resolve
echo $?                      # 0 = identical, 1 = something differs (verified both ways)""",
     "note": "Verified both ways: an untouched tree gives exit 0 and silence; append one line to one file and tar names that file and exits 1. This is the closest thing tar has to a verify command for content (as opposed to mere readability), and the exit code is the scriptable part."},
    {"repo": "tar", "slug": "absolute-paths-stripped",
     "title": "Why tar removes the leading / from absolute paths",
     "scenario": "You archived a file by its absolute path and the listing shows a relative name instead.",
     "code": """tar -cvf abs.tar /home/you/project/hello.txt
# tar: Removing leading `/' from member names     (verified warning)
tar -tf abs.tar   # -> home/you/project/hello.txt — stored RELATIVE""",
     "note": "Verified: tar strips the leading / at create time, warns you, and stores the relative name — you cannot accidentally build an archive that extracts back onto absolute paths. The -P flag overrides this; almost nothing you do wants -P, because an archive that writes to absolute paths on extraction is a loaded weapon, and tar makes you load it deliberately."},
    {"repo": "tar", "slug": "extract-one-file-exact-name",
     "title": "How to extract a single file from a tar archive — the name must match exactly",
     "scenario": "You need one file out of a big archive, and tar answers \"Not found in archive\" even though the file is in there.",
     "code": """tar -xvf archive.tar project/sub/notes.txt   # the stored name, verbatim
tar -xvf archive.tar notes.txt               # tar: notes.txt: Not found in archive (exit 2)""",
     "note": "The verified trap behind the most common tar failure: an archive made with tar -cf dot.tar -C dir . stores ./hello.txt, ./sub/notes.txt — and asking for hello.txt fails with exit 2 even though the file is right there. The fix is the exact stored name (./hello.txt) or the wildcard form (--wildcards '*hello.txt'). When in doubt, list first and copy the spelling."},
    {"repo": "tar", "slug": "extract-to-another-directory",
     "title": "How to extract a tar archive into a different directory — tar -C",
     "scenario": "The archive belongs in a restore directory, not in your current one.",
     "code": """mkdir -p /tmp/restore && tar -xf archive.tar -C /tmp/restore""",
     "note": "Verified limit: the target must already exist — -C to a missing directory fails with \"Cannot open: No such file or directory\", exit 2. tar creates the member paths inside the target, never the target itself; the mkdir -p is yours to write. -C can also appear several times in one command, between member groups."},
    {"repo": "tar", "slug": "strip-components",
     "title": "How to strip leading directories when extracting — --strip-components",
     "scenario": "The archive wraps everything in a top folder (or two) that you don't want in the result.",
     "code": """tar -xf deep.tar --strip-components=2    # src/sub/deep/data.bin lands as deep/data.bin""",
     "note": "Verified: created from src/sub/deep/data.bin, extracted with --strip-components=2, the first two components (src/sub) are dropped and the file lands at deep/data.bin, with nothing created above it. The standard move for archives that wrap everything in one top folder. Count carefully — members with fewer components than N are skipped silently."},
    {"repo": "tar", "slug": "wildcards-cross-directories",
     "title": "How tar wildcards match across directories — --wildcards and --no-wildcards-match-slash",
     "scenario": "You asked tar for sub/*.txt and it handed you files from sub/deep/ as well.",
     "code": """tar -xf tree.tar --wildcards 'sub/*.txt'                        # matches sub/deep/deep.txt TOO (verified)
tar -xf tree.tar --wildcards --no-wildcards-match-slash 'sub/*.txt'   # only sub/notes.txt (verified)""",
     "note": "Two verified differences from shell globbing. Without --wildcards, an extraction pattern is a literal member name — sub/*.txt is looked up as a file literally named that, and not found. With wildcards on, * matches / as well by default, so sub/*.txt reaches into sub/deep/; --no-wildcards-match-slash restores the shell-like one-level behavior. Quote the pattern — you want tar globbing it, not your shell."},
    {"repo": "tar", "slug": "overwrite-keep-old-files",
     "title": "How to stop tar overwriting your files — --keep-old-files and --skip-old-files",
     "scenario": "You're extracting into a live tree and the default behavior — silently overwriting everything — is not acceptable.",
     "code": """tar -xf archive.tar                        # default: silently overwrites existing files (verified)
tar -xf archive.tar --keep-old-files       # -k: refuses — "File exists", exit 2, your edit survives (verified)
tar -xf archive.tar --skip-old-files       # keeps existing files, exit 0, says nothing (verified)""",
     "note": "All three were run against a locally edited file. The default clobbers without a word — fine for restores, dangerous for \"just peek at one file\" extractions into a live tree. -k turns each collision into an error and the run into exit 2; --skip-old-files is the polite middle: extract what's missing, leave what exists, succeed."},
    {"repo": "tar", "slug": "extract-file-to-stdout",
     "title": "How to read a file inside a tar archive without extracting it — tar -xOf (-O)",
     "scenario": "You want to preview a config, or hash a payload, without anything touching the disk.",
     "code": """tar -xOf archive.tar project/notes.txt              # -O: content to stdout, nothing hits the disk
tar -xOf archive.tar project/data.bin | sha256sum   # hash a member without extracting it""",
     "note": "Verified byte-for-byte against the source file. Members come out in archive order when you name several. This is the read-only inspection tool: preview a config, hash a payload, pipe a member into another program — the filesystem is never touched."},
    {"repo": "tar", "slug": "exclude-files-by-extension",
     "title": "How to exclude files by extension at any depth — --exclude='*.tmp'",
     "scenario": "Your backup keeps swallowing temp files scattered through every level of the tree.",
     "code": """tar -cf backup.tar --exclude='*.tmp' project/""",
     "note": "Verified against a tree with top.tmp, sub/inner.tmp and sub/deep/x.tmp: all three vanished from the archive, everything else stayed. A pattern without a slash is compared against each member's basename, so it applies at every level of the tree. This is the form you want for junk extensions — *.tmp, *.log, *~."},
    {"repo": "tar", "slug": "exclude-anchored-path-pattern",
     "title": "How slash patterns anchor at the start of the name — --exclude with a path",
     "scenario": "You excluded src/sub/*.log and want to be sure the log in src/ itself survives — and to know how deep a slash pattern reaches.",
     "code": """tar -cf backup.tar --exclude='src/sub/*.log' src/   # src/app.log SURVIVES; src/sub/debug.log is dropped (verified)""",
     "note": "A pattern containing a slash is matched against the member name from its first character — anchored, not floating. And the anchoring has a sting, also verified: the * in a slash pattern still crosses /, so --exclude='src/*.tmp' removed the deep .tmp files under src/ as well. Anchored start, unanchored depth — hold both halves in your head at once."},
    {"repo": "tar", "slug": "tar-does-not-glob-on-create",
     "title": "Why tar archived only the top-level files — tar does not glob on create",
     "scenario": "You ran tar -cf a.tar *.txt inside a tree and the files in subdirectories are silently missing from the archive.",
     "code": """cd src && tar -cf a.tar *.txt     # the SHELL expands: only top-level .txt files are archived (verified)
cd src && tar -cf a.tar '*.txt'   # tar gets the literal name: "Cannot stat", exit 2 (verified)""",
     "note": "Both forms surprise. Unquoted, the shell expands *.txt before tar runs — files in subdirectories are silently not in the archive, because the shell's * doesn't descend. Quoted, tar receives *.txt as a filename and refuses: unlike extraction (with --wildcards), create-side operands are never globbed by tar. If you want a tree, name the directory; if you want a pattern, build the list with find … -print0 and -T - --null."},
    {"repo": "tar", "slug": "append-to-archive",
     "title": "How to append a file to a tar archive — tar -rf (and why the last copy wins)",
     "scenario": "One more file needs to go into an existing plain .tar — without rebuilding it.",
     "code": """tar -rf archive.tar project/hello.txt   # appends ANOTHER copy; the archive now holds the name twice (verified)
tar -xf archive.tar                     # both copies are written in order — the LAST one wins on disk (verified)""",
     "note": "Append does not replace: it adds a second member with the same name, and extraction replays the archive front to back, so the later copy is what remains. The hard limit, verified: on a compressed archive -r dies with \"Cannot update compressed archives\", exit 2 — a compressed stream has no end of the last member you can seek to. Appending is a plain-tar-only operation."},
    {"repo": "tar", "slug": "update-archive-newer-files",
     "title": "How to add only changed files to an archive — tar -uf (update)",
     "scenario": "A plain archive should pick up just the files that changed since it was made.",
     "code": """tar -uf archive.tar project/   # files whose mtime is newer than their archived copy get appended""",
     "note": "Verified both halves: with nothing changed, -u is a true no-op — exit 0, archive byte-size unchanged; after touching one file, exactly that file is appended (as a second copy — the last-wins rule from appending applies). Same compressed-archive ban as -r. -u is a poor man's incremental for a single directory; the real thing is the snapshot machinery on the next pages."},
    {"repo": "tar", "slug": "incremental-backup-listed-incremental",
     "title": "How to make incremental tar backups — --listed-incremental (-g)",
     "scenario": "A full backup every night is too much; you want a level-0 base and small level-1 backups of what changed.",
     "code": """tar -cf level0.tar -g snapshot.snar project/   # level 0: everything; snapshot.snar records the state
tar -cf level1.tar -g snapshot.snar project/   # level 1: only what changed since (verified: 1 of 2 files)""",
     "note": "The snapshot file is the memory of the chain: level 0 records the state, and level 1 then holds only the modified file (verified end to end: level 0 held both test files, level 1 only the changed one). Keep the .snar file with the chain — every later level reads it. Restores have their own catch, on the next page."},
    {"repo": "tar", "slug": "restore-incremental-deleted-files",
     "title": "Restoring incremental tar backups — keep the -g, or deleted files come back",
     "scenario": "You restored a level-0 + level-1 chain and a file you deleted last week is sitting in the tree again.",
     "code": """# restore — IN ORDER, and keep the -g:
tar -xf level0.tar -g restore.snar -C /restore && tar -xf level1.tar -g restore.snar -C /restore""",
     "note": "The catch that bites in real restores, verified: a file deleted between levels is removed on restore only if you extract with -g — with it, the deleted file is gone; without it, the plain restore quietly resurrects it. Extract the levels in order, into the same target, keeping the -g on every step. Incremental archives restored without their snapshot semantics are not the backup you think you have."},
    {"repo": "tar", "slug": "preserve-permissions-on-extract",
     "title": "How to preserve exact permissions when extracting — tar -xp (-p)",
     "scenario": "Your 777 file came out of the archive as 755, and a setuid script lost its setuid bit.",
     "code": """tar -xf archive.tar        # as a normal user: stored modes are trimmed by your umask (verified)
tar -xpf archive.tar       # p = --preserve-permissions: stored modes land exactly""",
     "note": "Verified as an unprivileged user with umask 022: a file stored as 777 extracted as 755, and a setuid script stored as 4755 came out as plain 755 — the setuid bit is stripped for non-root extractors no matter what. With -p, the 777 survived intact. Root plays by different rules — root extraction also restores the archived owners by default (--no-same-owner opts out). Know which user your restore runs as before you promise anyone their modes back."},
    {"repo": "tar", "slug": "symlinks-hardlinks-dereference",
     "title": "How tar stores symlinks and hardlinks — and how -h stores content instead",
     "scenario": "You need to know whether the archive preserves your link structure — or ships self-contained copies of the content.",
     "code": """tar -tvf links.tar   # symlink member: "l … link.txt -> hello.txt"; hardlink: "h … hard2.txt", size 0 (verified)
tar -chf deref.tar project/   # h = --dereference: every link becomes a regular file with the content (verified)""",
     "note": "By default tar preserves the link structure: a symlink is archived as a symlink, and the second name of a hardlinked file is archived as a link to the first (extracting restores the shared inode — verified). -h flips it: the archiver follows links and stores the content under each name. Dereferenced archives are bigger but self-contained — the right choice when the link targets live outside the tree you're archiving."},
    {"repo": "tar", "slug": "stream-archive-over-ssh",
     "title": "How to send a tar archive over ssh — streaming with -f -",
     "scenario": "You need a directory tree on another machine, with no shared storage and no temp space for an archive file.",
     "code": """tar -cf - project/ | tar -xf - -C /restore              # local pipe form (verified end to end)
ssh host 'tar -cf - project/' | tar -xf - -C /restore   # same bytes, the network is the pipe
ssh host 'tar -xf - -C /restore' < archive.tar          # push an archive the other way""",
     "note": "-f - makes the archive stdin/stdout, and once it's a stream, any transport works — the ssh forms are the local pipe with a network in the middle (the pipe form is what was verified here; there is no sshd on the test box, and the tar side of both commands is identical). Add z on both ends to compress in flight. This is also how you archive to a machine with no shared storage."},
    {"repo": "tar", "slug": "split-archive-into-parts",
     "title": "How to split a tar archive into parts and reassemble it — split + cat",
     "scenario": "The archive is too big for the channel — a file-size limit, a FAT stick, an upload cap.",
     "code": """tar -czf - project/ | split -b 200M - part.     # part.aa, part.ab, … (verified with small parts)
cat part.* | tar -tzf -                          # glob order = byte order; verify before extracting""",
     "note": "Verified: a gzipped stream chopped into 200-byte parts reassembled through cat part.* listed perfectly. Two disciplines: the parts must be fed back in lexicographic order — the shell glob does this, a hand-typed list might not — and you verify the reassembled stream (-t) before you trust it, because a missing middle part is exactly the truncation failure described on the verify page."},
    {"repo": "tar", "slug": "verify-archive-integrity",
     "title": "How to verify a tar archive — full listing, sha256, and the truncation caveat",
     "scenario": "You want proof an archive is intact — and to know exactly what that proof does and doesn't cover.",
     "code": """tar -tzf archive.tar.gz >/dev/null; echo $?   # 0 = the whole stream parsed (verified on intact archive)
sha256sum archive.tar.gz > archive.tar.gz.sha256   # integrity of the FILE, from outside tar""",
     "note": "tar stores no per-file checksums you can audit later (the header checksum only guards header corruption), so verification is layered: a full listing that reaches the end proves the stream is readable; sha256sum proves the file is unchanged since you hashed it; --diff proves content against a live tree. And one verified limit on the listing test: a plain archive cut short inside its trailing zero-block padding still exits 0, with only a \"tar: A lone zero block\" warning — a mid-member cut is what produces the exit-2 \"Unexpected EOF in archive\". Exit 0 means everything present parsed, not that nothing is missing."},
    {"repo": "tar", "slug": "exit-codes",
     "title": "tar exit codes — 0, 1 and 2, and what each one really means",
     "scenario": "Your backup script treats every non-zero exit as failure — or ignores stderr entirely — and both habits are wrong.",
     "code": """echo $?   # 0 = success · 1 = "differs / changed while reading" · 2 = fatal""",
     "note": "Verified one by one: 1 is a warning with content — --diff naming a modified file, or \"file changed as we read it\" when a 1.2 GiB file kept growing during the read (the archive was made, but something in it is stale). 2 means the operation did not happen: a member that isn't in the archive, -r / -u / --delete on a compressed archive, an archive cut short mid-member, -C to a directory that doesn't exist. Scripts that only test \"non-zero = failed\" will treat a good backup of a busy filesystem as a failure every night; scripts that ignore stderr will miss the 1s that matter."},
]
