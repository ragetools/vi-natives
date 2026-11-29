---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_INPUT_STATE

```c
// 0x6FB8352B1760566E
void _GET_VEHICLE_INPUT_STATE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03826A80",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_VEHICLE_INPUT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, &out): 143826cf0 goes component 0x14548bea0 -> 144da6540 -> +0x10a0 +0x2b40 and fills out through 143819880 with the script handler +0x270; scripts read it before a helper that compares inputs; meaning not established"
}
```
