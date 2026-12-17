# Packed-Heap Multi-Hub Dijkstra: 32 Road Networks

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/akhmadabid123-source/makefun-road-networks-32/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/akhmadabid123-source/makefun-road-networks-32/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Multi-source Dijkstra over up to 32 weighted directed road networks:
packed edges `(v << 20) | w`, packed heap entries `(d << 13) | node`,
reachable count and distance sum accumulated at settle time with
early exit. Reads `/input/<id>.in`, writes `/output/<id>.out`, one
`count sum` line per map. Verified on the public sample (5 11) and
300 randomized cases against a reference Dijkstra; ~0.10-0.12s on
80,000-road synthetic cases.

MIT licensed. An original entry for the make.fun bounty
https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5
