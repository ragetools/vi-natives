---
ns: SCRIPT
aliases: ["HAS_COLLISION_FOR_MODEL_LOADED"]
confidence: rage.tools estimate low
---
## _HAS_ENTRY_FOR_PED

```c
// 0xAF22F749C8DEC91C
BOOL _HAS_ENTRY_FOR_PED(unsigned int p0, Entity p1);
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
 "estimate": "SCRIPT::_HAS_ENTRY_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 142de6770: hash map DAT_14ab76cf8/d00 (robbery manager globals) -> list (+0x1c count, +0x20 ptrs) -> 142de6aa0 tests the ped; scripts call native.func_02897A to add the ped when it returns false",
 "scripthook_vi_guess": "HAS_COLLISION_FOR_MODEL_LOADED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
