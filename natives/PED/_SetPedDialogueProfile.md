---
ns: PED
aliases: ["_SET_PED_ESCORT_CHARACTER"]
confidence: rage.tools estimate low
---
## _SET_PED_DIALOGUE_PROFILE

```c
// 0x27BE6103257184C7
void _SET_PED_DIALOGUE_PROFILE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8240",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_DIALOGUE_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "writes the hash to +0x1040 of component 0x2000f (adding the component when missing); scripts pass character hashes rosebud, cullen, kordell, francisco or 0 after SET_PED_RELATIONSHIP_GROUP_HASH(rel_player_ally). Role guessed."
}
```
