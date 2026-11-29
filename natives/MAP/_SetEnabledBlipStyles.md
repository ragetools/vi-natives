---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_ENABLED_BLIP_STYLES

```c
// 0x85DB40816CF87C8E
void _SET_ENABLED_BLIP_STYLES(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2F00",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_ENABLED_BLIP_STYLES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (HashString[]) -> FUN_1423916a0 on DAT_149e24e00: clears +0x37c and applies FUN_1427f8140 (DAT_149df78e0+0xc80 lookup) to each hash; the array form of 0x63FD (mode 0 of the shared.cs switch when the list holds more than one); noun a guess"
}
```
