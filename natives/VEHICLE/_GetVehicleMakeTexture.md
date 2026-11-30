---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MAKE_TEXTURE

```c
// 0xF5794C05D9290ABC
Any _GET_VEHICLE_MAKE_TEXTURE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86A10",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_MAKE_TEXTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle: fitted type-0x39 item (make filter) overrides, else archetype model -> make record +0x28 via text/asset helper; scripts pair it with _GET_VEHICLE_MAKE_NAME_HASH text in a UI triple. Vehicle form of 925C."
}
```
