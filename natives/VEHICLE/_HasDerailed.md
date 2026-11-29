---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _HAS_DERAILED

```c
// 0x3090BE32D0316550
BOOL _HAS_DERAILED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87FA0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_HAS_DERAILED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: CVehicle type byte +0x30 == 2 and +0xfa in 12..14 (train), train component 140830a60 byte +0xd8 bit 2; callers skip vehicle states 2/3 when true; the meaning of the bit is unknown"
}
```
