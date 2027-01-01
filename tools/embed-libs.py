#!/usr/bin/env python3
"""Copy the library closures into WebMixer.lua (the MPC loads ONE signed file per script, there is no require).

    python tools/embed-libs.py           rewrite the marked blocks
    python tools/embed-libs.py --check   exit 1 if a block is out of date (CI)

Two closures are in lib/. The other two come from mpc-live-library and mpc-live-web-server, checked out next to this repository; without them their blocks stay
as they are. Each source file is one closure, "return (function() ... end)()"; its leading comment stays behind.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIBS = {"S.lib": "mpc-live-library/live-library.lua", "S.host": "mpc-live-web-server/live-web-server.lua", "S.newtrack": "lib/newtrack.lua", "S.levels": "lib/levels.lua"}


def read(path):
    raw = path.read_bytes().decode("utf-8")
    return raw.replace("\r\n", "\n"), "\r\n" in raw


def main():
    target = ROOT / "WebMixer.lua"
    text, crlf = read(target)
    new = text
    for name, src in LIBS.items():
        path = ROOT / src if src.startswith("lib/") else ROOT.parent / src
        if not path.exists() and not src.startswith("lib/"):
            print("embed-libs: %s is not here, its block was not looked at" % src)
            continue
        body = read(path)[0]
        body = body[body.index("\nreturn (function()") + len("\nreturn "):].rstrip("\n")
        pattern = re.compile(r"(-- BEGIN %s[^\n]*\n).*?(-- END %s\n)" % (re.escape(src), re.escape(src)), re.S)
        new, n = pattern.subn(lambda m: "%s%s = %s\n%s" % (m.group(1), name, body, m.group(2)), new)
        if n != 1:
            sys.exit("embed-libs: %s: %d marked blocks, expected 1" % (src, n))
    if new == text:
        print("embed-libs: WebMixer.lua is up to date")
    elif "--check" in sys.argv:
        sys.exit("embed-libs: WebMixer.lua is out of date, run python tools/embed-libs.py")
    else:
        target.write_bytes((new.replace("\n", "\r\n") if crlf else new).encode("utf-8"))
        print("embed-libs: WebMixer.lua updated")


if __name__ == "__main__":
    main()
