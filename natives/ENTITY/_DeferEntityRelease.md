---
ns: ENTITY
aliases: ["_DEFER_ENTITY_FRAGMENT_RESET"]
confidence: rage.tools estimate low
---
## _DEFER_ENTITY_RELEASE

```c
// 0xC4E16243430F7907
void _DEFER_ENTITY_RELEASE(Entity p0, BOOL p1, int p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03CD0070",
 "calls": 399,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "ENTITY::_DEFER_ENTITY_RELEASE",
 "estimate_confidence": "low",
 "estimate_evidence": "Appends {entity, bool, int, bool} to queue 0x1492df9d8 (0x1c stride) flushed later by 0x140f266a0; scripts call it on tagged vehicles with (0,0,0). Effect unidentified."
}
```
