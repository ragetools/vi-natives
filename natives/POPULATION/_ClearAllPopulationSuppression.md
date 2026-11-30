---
ns: POPULATION
aliases: ["_CLEAR_AMBIENT_POPULATION_SUPPRESSION"]
confidence: rage.tools estimate low
---
## _CLEAR_ALL_POPULATION_SUPPRESSION

```c
// 0x1AA6FC204BED798C
void _CLEAR_ALL_POPULATION_SUPPRESSION();
```

## Research
```json
{
 "rva": "0x044FD000",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_CLEAR_ALL_POPULATION_SUPPRESSION",
 "estimate_confidence": "low",
 "estimate_evidence": "(): drains the lock-free queue at DAT_149e256f0/0x14926a708 and destroys the entries of two pools (0x14926a618, 0x149269df0); called on a character-switch path and when script flag 0x100000 is set; content of the queue not identified"
}
```
