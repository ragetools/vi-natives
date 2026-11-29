---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ATTACK_FLAG_OF_COMPOUND

```c
// 0xE34666972583A6E1
void _SET_ATTACK_FLAG_OF_COMPOUND(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C12700",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_ATTACK_FLAG_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, bit, BOOL): thunk_FUN_142afaa00 -> compound record thunk_FUN_142af9690 (map DAT_147bd1c80, 0xa0-byte entries, same record as 3178/BC21 and the shipped compound setters), sets/clears bit of the bitset at +0x24; program 0x36E7F7BD sets bits 1..6 in its combat state machine next to _TRIGGER_MUSIC_EVENT_WITH_HASH; must sort SET_ANIMPOSTFX..SET_BINK, so the word is a gue"
}
```
