#!/usr/bin/python3
"""Pick the previous tag in the same release cycle as NEW_TAG.

Usage: git tag --list 'v*' | find_previous_cycle_tag.py NEW_TAG

Tag format expected: vMAJOR.MINOR.RELEASE-BUILD[bBETA]
A "cycle" is the (MAJOR, MINOR) pair, so v4.4.7-0 and v4.4.6-0 share the
4.4 cycle. The previous tag is the highest one strictly less than NEW_TAG.

Ordering within a cycle: RELEASE, then BUILD, then BETA. A stable tag
(no `bN` suffix) ranks above any beta with the same RELEASE/BUILD, since
betas precede the stable release.

Prints the chosen tag to stdout, or nothing if no previous tag in the
cycle exists or NEW_TAG itself doesn't parse.
"""
import sys
import re

TAG_RE = re.compile(r"^v(\d+)\.(\d+)\.(\d+)-(\d+)(?:b(\d+))?$")


def parse(tag):
    m = TAG_RE.match(tag.strip())
    if not m:
        return None
    major, minor, release, build, beta = m.groups()
    beta_key = int(beta) if beta else float("inf")
    return (int(major), int(minor), int(release), int(build), beta_key)


def main():
    if len(sys.argv) < 2:
        return
    new_tag = sys.argv[1].strip()
    new_key = parse(new_tag)
    if new_key is None:
        return
    cycle = new_key[:2]
    candidates = []
    for line in sys.stdin:
        tag = line.strip()
        if not tag or tag == new_tag:
            continue
        key = parse(tag)
        if key is None or key[:2] != cycle or key >= new_key:
            continue
        candidates.append((key, tag))
    if candidates:
        candidates.sort()
        print(candidates[-1][1])


if __name__ == "__main__":
    main()
