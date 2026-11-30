---
ns: PED
aliases: ["_SET_AS_COMPANION_OF_PED"]
confidence: rage.tools estimate low
---
## _SET_BLOCK_EVENTS_FOR_BUDDY_PEDS

```c
// 0xC753288C9B024633
void _SET_BLOCK_EVENTS_FOR_BUDDY_PEDS(Ped p0, Ped p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD5B20",
 "calls": 160,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_SET_BLOCK_EVENTS_FOR_BUDDY_PEDS",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, ped, bool, bool) -> 144be3a00: needs one player ped, creates components 0x26/0x2000e/0x20010/0x2003a/0x20023 on both and joins the other ped to the player's 0x2000e group; 160 calls pairing perschar peds"
}
```
