---
ns: POPULATION
confidence: rage.tools estimate low
---
## _CLEAR_AMBIENT_SPAWN_GROUP_TIMER

```c
// 0xE79FE3E332369F3B
void _CLEAR_AMBIENT_SPAWN_GROUP_TIMER(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD130",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "POPULATION::_CLEAR_AMBIENT_SPAWN_GROUP_TIMER",
 "estimate_confidence": "low",
 "estimate_evidence": "(group index): bounds-checked against DAT_14a951d10, writes FLT_MAX to spawn group DAT_14a951d08[group] +0x10C; scripts pass the index from _FIND_AMBIENT_SPAWN_GROUP_AT_COORDS; field meaning guessed"
}
```
