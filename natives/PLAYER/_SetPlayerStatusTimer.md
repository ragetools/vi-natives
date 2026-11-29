---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_STATUS_TIMER

```c
// 0x6880512C68E877A4
void _SET_PLAYER_STATUS_TIMER(int p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045084B0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_STATUS_TIMER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, int ms, int mode) -> FUN_1445101d0: player-info component FUN_144da6540 +0x10d8 object +0x18 = {mode, now (DAT_14abbef40) + ms} via FUN_14067b3e0; coastguardraid passes (player, 3600000, 0) beside the crime-suppression setters 0xD41C/0x17F3 and clears with (player,0,0) for both protagonists; another script passes (6000, 2); the reader of +0x18 was not found, so the state i"
}
```
