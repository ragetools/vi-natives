---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_RENDERED_INOPERABLE

```c
// 0xE8C4A6C5DC9806C9
BOOL _IS_VEHICLE_RENDERED_INOPERABLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A600",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_RENDERED_INOPERABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> 140203f50(vehicle) and component 144db7a10 byte +0x224 bit 2 (1450c9890, the bit 0x8153 returns ungated); scripts treat it as a failure state with 0xF6EE (tyre burst) and 0x72A0; meaning of the bit unknown"
}
```
