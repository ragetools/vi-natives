---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_BREAK

```c
// 0x22EEEF23623D1351
Entity _ROPE_BREAK(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04461520",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "PHYSICS::_ROPE_BREAK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (rope, &point spec) -> handle: needs length +0xa0 != 0 and no child +0x238, sets the 1413ef5e0 flag when +0x1bc bit 5, then 140802d80 builds a new rope from the spec (type 2 = distance, script passes 0.05) and returns its script handle (1402a6520 type 2); gangexecution breaks each rope then deletes it (0xCF5F)"
}
```
