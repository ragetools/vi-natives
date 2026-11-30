---
ns: PLAYER
aliases: ["_INHIBIT_PLAYER_CRIMES_THIS_FRAME"]
confidence: rage.tools estimate low
---
## _IGNORE_PLAYER_CRIMES_THIS_FRAME

```c
// 0xAE493F570ABD521B
void _IGNORE_PLAYER_CRIMES_THIS_FRAME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502890",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_IGNORE_PLAYER_CRIMES_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "(player) -> sets bit 0x10 of local player info +0x10a0 +0x14, the object holding the driving-offence timers; prologue calls it each frame beside the density multipliers. Sorts between HOLD_* and INCLUDE_*."
}
```
