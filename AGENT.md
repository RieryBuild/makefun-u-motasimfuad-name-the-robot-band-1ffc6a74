# AGENT.md

## What was built

A one-line text entry for make.fun's "Name the Robot Band" bounty
(u-motasimfuad-name-the-robot-band-1ffc6a74): a funny robot band name plus a
few words on its hit song, under 200 characters.

## The line

Debbie the Parking Meter: 'I Ate 86 Quarters, Then Towed the Hand That Fed Me'

## How to run it

```sh
python3 main.py
```

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with no trailing
newline. The line is a literal in the file.
