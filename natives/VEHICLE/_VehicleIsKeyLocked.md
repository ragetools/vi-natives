---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _VEHICLE_IS_KEY_LOCKED

```c
// 0x4ED3FB8C7EAA94AF
BOOL _VEHICLE_IS_KEY_LOCKED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A96D60",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_VEHICLE_IS_KEY_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "145e8b2c0: component 1450572a0 byte +0x11 & 0x30 (bits 12/13 of flags +0x10, bit 13 the needs-keys bit); scripts refuse entry/hotwire with a reason code when true."
}
```
