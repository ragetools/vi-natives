---
ns: MISC
confidence: rage.tools estimate low
---
## _FORCE_APPLY_OUTFIT_COLLECTION_TO_PED_WITH_OVERRIDES

```c
// 0xE8D8030504D180D3
BOOL _FORCE_APPLY_OUTFIT_COLLECTION_TO_PED_WITH_OVERRIDES(int p0, Any p1, Entity p2, Any p3, Any p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E845B0",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "MISC::_FORCE_APPLY_OUTFIT_COLLECTION_TO_PED_WITH_OVERRIDES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int16 collection, i64, CPed, i64, i64, flags) -> 142772770, the same core as its sibling 0x445E49C55E96BD9E (collection, i64, ped, flags); shared.cs chooses between them; X_WITH sorts before X; verb guessed"
}
```
