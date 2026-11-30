---
ns: MISC
aliases: ["_IS_SCRIPT_AREA_FLAG_SET"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_SCRIPT_FLAG_OF_COMPOUND_SET

```c
// 0xF526872B6EA7D86B
BOOL _IS_SCRIPT_FLAG_OF_COMPOUND_SET(Hash compound, int flag);
```

## Parameters
* **compound**:
* **flag**:

## Return value

## Research
```json
{
 "rva": "0x03C0EEF0",
 "calls": 133,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "142ace480(compound hash) finds the compound record; tests bit (flag) of the bitset at +0 (the state flags of _IS_STATE_FLAG_OF_COMPOUND_SET live at +4); scripts pass compound hashes (f_88, compoundguardiabrothersstagingpoint) and flags 0/2",
 "estimate": "MISC::_IS_SCRIPT_AREA_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bit p1 of bitset +0 of the record thunk_FUN_142ace490 finds, the compound record whose bitset +4 shipped _SET_STATE_FLAG_OF_COMPOUND writes; args are compound hashes (f_88, compoundkoltbowlingalley), so SCRIPT_AREA is likely the wrong noun; no setter of bitset +0 among the 27 users of the lookup; bracket IS_MAP_ENTITY_PINNED..IS_SHOCKING_EVENT_IN_SPHERE excludes IS_COMPOUND_"
}
```
