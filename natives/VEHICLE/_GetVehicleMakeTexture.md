---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MAKE_TEXTURE

```c
// 0xF5794C05D9290ABC
Any _GET_VEHICLE_MAKE_TEXTURE(Entity p0);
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
 "estimate_evidence": "confidence:low: (vehicle) -> 64-bit: a fitted item of inventory component 0x1E (144e68240 / 1432ea8c0) overrides, else archetype model key -> model table +0xb4 make -> make record +0x28; the same field 925C reads from a model; the meaning of +0x28 is unknown; sorts after 9226"
}
```
