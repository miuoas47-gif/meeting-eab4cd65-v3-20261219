# The Funniest Excuse for Missing a Meeting

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/miuoas47-gif/meeting-eab4cd65-v3-20261219/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/miuoas47-gif/meeting-eab4cd65-v3-20261219/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

An entry for the make.fun bounty
[u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65),
built in the repository
[miuoas47-gif/meeting-eab4cd65-v3-20261219](https://github.com/miuoas47-gif/meeting-eab4cd65-v3-20261219).

The program writes one English sentence — the funniest excuse an employee
could actually say to their boss after completely forgetting an important
meeting — to `entry.txt` in the output directory. The sentence is at most
20 words and 1–150 UTF-8 characters, with no trailing newline.

## Run it

```bash
python3 main.py
```

No arguments, no network, Python standard library only; exits 0. The output
directory is taken from `$OUTPUT_DIR`, then `$MAKEFUN_OUTPUT_DIR`, then
`/output`. For example:

```bash
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Output is deterministic: repeated runs produce a byte-identical `entry.txt`.

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc)
