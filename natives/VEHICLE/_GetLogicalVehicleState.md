---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_LOGICAL_VEHICLE_STATE

```c
// 0x67AB7A0838693A63
BOOL _GET_LOGICAL_VEHICLE_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A83F70",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_LOGICAL_VEHICLE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash) -> bool: component 144e9dbe0, 14006bd00 maps the hash to one of 64 slots and returns the slot's state; scripts read it with 0x79CE36F6A8616FA2 and 0x4D649D5A69C1BD17 after 0xFC9D0AD97D30A03C into one struct; bracket 0x4D649D5A69C1BD17..GET_MAKE_NAME_FROM_VEHICLE_MODEL"
}
```
