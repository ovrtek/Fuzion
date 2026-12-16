# H11 S0b on Windows: excerpts of the tracebacks outside handlers

- **What it is:** your sanitized output of `WINDOWS_H11_DIAG.md` §2.1
  (S0b), archived unchanged as `h11-s0b-excerpts-sanitized.txt`.
  - SHA-256: `a9ea641c15667087bcaa7f7d084d095fae5da0420784bbb46cf826729ec703e6`.
  - 189 lines, Windows line ends, no byte-order mark. It still holds
    Blender's colour codes (`ESC[37m`) as it printed them.
- **Source:** the 27 export logs in `C:\Fuzion\TestResults-si-2b-r2` in
  which your S0 scan found a traceback outside handler blocks: nine
  phases, each under the Fuzion, previous and stock SDK copies.
- **Your check (16 December 2026):** you compared all 27 entries with
  their original logs:
  - 27 logs checked, 27 matching `Traceback (most recent call last):`
    lines;
  - 27 of them are the log's last line, and 0 have any line after them;
  - 0 logs missing or mismatched.
- **Consistent with the file itself:** each excerpt's line range ends at
  the header's own line number. S0b's block stops at the log's last line
  when it is fewer than 40 lines away, so that is a second sign that
  every header is the last line of its log.
- **Classification** (your instruction, 16 December 2026): incomplete,
  end-of-file traceback headers, cause unknown. They are not 27
  confirmed defects, they are not attributed to C25, and they are not
  dismissed as harmless. Review: `H11_RESULTS.md` §15.
