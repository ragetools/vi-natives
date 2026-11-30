---
ns: SCRIPT
aliases: ["HAS_COLLISION_FOR_MODEL_LOADED", "_HAS_ENTRY_FOR_PED"]
confidence: rage.tools estimate low
---
## _HAS_MEMBERSHIP_FOR_PED

```c
// 0xAF22F749C8DEC91C
BOOL _HAS_MEMBERSHIP_FOR_PED(Hash p0, Ped p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04469580",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_HAS_MEMBERSHIP_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "142de6770: hash map DAT_14ab76cf8/d00 (beside the robbery tables, shared with CHANGE_PLAYER_PED) -> per-hash list (+0x1c count, +0x20 ptrs) -> 142de6aa0 tests the ped; scripts call native.func_02897A to add the player when false; noun is a guess",
 "scripthook_vi_guess": "HAS_COLLISION_FOR_MODEL_LOADED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
