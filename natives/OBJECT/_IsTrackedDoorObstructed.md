---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_TRACKED_DOOR_OBSTRUCTED

```c
// 0xB6A97E8EE814A32A
BOOL _IS_TRACKED_DOOR_OBSTRUCTED(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD4B20",
 "calls": 65,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_TRACKED_DOOR_OBSTRUCTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: door record byte +0x36 bit 5 (flag bit 21), the twin of 0xAFA6 (bit 4); same close-door guard in scripts; meaning not read; sorts after 0x1F24"
}
```
