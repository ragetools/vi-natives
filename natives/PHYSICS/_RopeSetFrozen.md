---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_SET_FROZEN

```c
// 0xB333AB9E28861EC7
void _ROPE_SET_FROZEN(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04461B40",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PHYSICS::_ROPE_SET_FROZEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (rope, bool): 1413ef5e0 sets bit 0 of +0x1bc (only when +0x1b8 == 0) and calls 141c716f0 on change; 0x22EE sets the same flag before breaking; kidnap clears it after 0x1201; FROZEN is a guess"
}
```
