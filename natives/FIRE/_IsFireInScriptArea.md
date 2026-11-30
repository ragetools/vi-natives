---
ns: FIRE
confidence: rage.tools exe-ghidra-medium
---
## _IS_FIRE_IN_SCRIPT_AREA

```c
// 0x051A91985E653B3A
BOOL _IS_FIRE_IN_SCRIPT_AREA(int scriptArea, BOOL p1);
```

## Parameters
* **scriptArea**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0EB00",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(script area, bool) -> 144f1f810 area, then walks the bitmask pool DAT_14ab83ed0 (0x250-byte entries, active flag +0x124, position +0x20) and tests each position with the script-area test shared with _IS_EXPLOSION_IN_SCRIPT_AREA.",
 "estimate": "FIRE::_IS_FIRE_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scriptArea, bool) -> 144f1f810 area, then 143a11750 walks a bitmask pool at DAT_14ab83ed0 (0x250-byte entries, flags +0x124 & 0x401 == 1, position +0x20) and tests each position with the area shape (vfunc +0x40); pool identity (fire) unverified; callers pass 0x2C024B66 area ids with 1, near HAS_OBJECT_BEEN_BROKEN; sorts after _IS_FACTION_OF_TYPE, before IS_MAP_ENTITY_PINNED"
}
```
