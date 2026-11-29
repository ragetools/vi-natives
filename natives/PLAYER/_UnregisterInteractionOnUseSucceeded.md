---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNREGISTER_INTERACTION_ON_USE_SUCCEEDED

```c
// 0x85D46A373AFC11FC
void _UNREGISTER_INTERACTION_ON_USE_SUCCEEDED(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A890",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_INTERACTION_ON_USE_SUCCEEDED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, delegate) -> FUN_145a6ef50 -> FUN_145a6ef80: removes the delegate from the list +0x888/+0x88c/+0x890 that 0x738CECCD5D3E098C appends to (FUN_145993a20); 738C callbacks run the success branch (func(p0, 1)) whose failure twin fires from a 15 s timer; second callback pair of the mirrored run; event word guessed"
}
```
