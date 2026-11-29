---
ns: PED
aliases: ["IS_CONVERSATION_PED_DEAD"]
confidence: rage.tools estimate low
---
## _IS_COVERED_IN_BLOOD

```c
// 0x97604F3347D5F23A
BOOL _IS_COVERED_IN_BLOOD(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF6C0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_COVERED_IN_BLOOD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_140081b10(ped, 0) sums component FUN_14534c940 levels of types 0x10010/0x10020/0x10040 and compares >= DAT_14aaf40d4; discoverables ORs it with _IS_ANIMAL_SKINNED(player); noun is a guess",
 "scripthook_vi_guess": "IS_CONVERSATION_PED_DEAD",
 "scripthook_vi_confidence": "inferred-medium"
}
```
