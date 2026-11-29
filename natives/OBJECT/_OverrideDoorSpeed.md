---
ns: OBJECT
confidence: rage.tools estimate low
---
## _OVERRIDE_DOOR_SPEED

```c
// 0xBF05E2EF908F9B47
void _OVERRIDE_DOOR_SPEED(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD4CD0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_OVERRIDE_DOOR_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id, int) -> void: the handler drops the int and only computes the door entity component (142c13020) with no effect, a compiled-out body; scripts call it with 100 right after _SET_DOOR_OPEN_RATIO; name from that call alone"
}
```
