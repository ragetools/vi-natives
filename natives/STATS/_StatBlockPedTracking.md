---
ns: STATS
aliases: ["_STAT_ADD_COMBAT_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _STAT_BLOCK_PED_TRACKING

```c
// 0xBCB8D01730405DC9
void _STAT_BLOCK_PED_TRACKING(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04463430",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves the ped, looks up its component (145049640) and ORs 0xC into byte +0x13; 141b93300 (reached by 0xF35BC47A) returns early when bit 4 of that byte is set. Drug-trip script calls it on staged peds. Noun guessed to fit the window. | third blind reading agrees: _STAT_BLOCK_KILL_TRACKING_FOR_PED"
}
```
