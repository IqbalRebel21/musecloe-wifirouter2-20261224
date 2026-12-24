# The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/IqbalRebel21/musecloe-wifirouter2-20261224/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/IqbalRebel21/musecloe-wifirouter2-20261224/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

A one-line comedy entry for the make.fun bounty "The Funniest One-Line
Excuse Your Wi-Fi Router Gave for Dropping Your Call".

## How it works

`main.py` holds a pool of candidate excuses, each written from a different
comedy engine built on a router-specific mechanism: QoS traffic ranking,
DHCP lease reassignment, guest-network demotion, a parental-control
curfew, a mesh-node vote, packet solidarity, band steering, and an LED
verdict. Saturated cliches (microwave interference, a cat on the router,
"needed a rest", weak signal, a generic firmware update) are excluded by
a hard gate.

Every candidate is scored against the judge's five criteria in the
judge's order: on-subject excuse for dropping the call, surprising twist,
deadpan router voice, tightness with no padding, and a punchline that
lands on the final words. Candidates then play a pairwise round-robin
under those ordered criteria, and the winner is written out.

This is a round-2 iteration. The round-1 line listed three hiding places
before a generic punchline and ranked far outside the paid places; this
version is far shorter, carries one joke only, and puts a specific
device-logic twist at the very end of the line.

## Output

Running the program writes exactly one line (1-160 characters, UTF-8) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt` when
the environment variable is not set:

```sh
python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
