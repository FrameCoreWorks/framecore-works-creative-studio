# Idea seeds

Random pushes away from the first idea, for an open brief ([method](../../references/ideation-method.md#draw-a-seed)). Original Studio lists: 40 viewpoints of ordinary people, 40 worlds with their own rules, 24 turns and 16 limits.

```sh
python3 draw.py                  # three sets, one per direction
python3 draw.py --directions 5   # 1 to 8 sets
python3 draw.py --seed 4242      # repeat an earlier draw
```

Python's standard library only; it reads `seeds.json`, writes no file and sends nothing.

Why random: a model asked the same thing gives nearly the same ideas to everyone. In a 2026 study, viewpoints of ordinary people together with listing ideas before developing them gave the widest spread of ideas, about as wide as people's own ([two mechanisms of idea convergence](https://arxiv.org/html/2602.20408)); an unrelated context raised judged novelty and lowered usefulness ([ICCC 2026](https://computationalcreativity.net/iccc26/papers/ICCC26_paper_171.pdf)), which is why a seed must connect to a fact of the brief or be dropped. Both studies measured short text ideas, not finished films or graphics.
