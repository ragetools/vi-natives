---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CLEAR_FORCED_VEHICLE_STATE

```c
// 0xBF4D48DAFE1A0EC1
void _CLEAR_FORCED_VEHICLE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7F9C0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_FORCED_VEHICLE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle): component 0x3000A (144dc4490) byte +0x3C00 = 0; its setter 0x54C380911DBA2857 writes the byte (145e8b980, values 1,4,10,16,21), scripts call one or the other next to _ACTIVATE/_DEACTIVATE_VEHICLE_FLAG_OVERRIDE; noun is a guess inside CLEAR_CARGO..CLEAR_INVENTORY"
}
```
