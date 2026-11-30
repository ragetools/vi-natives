---
ns: PED
aliases: ["_IS_PED_RESTRAINED"]
confidence: rage.tools estimate low
---
## _IS_PED_RIDING_ON_ENTITY

```c
// 0x10D1FB2EFD7EC52E
BOOL _IS_PED_RIDING_ON_ENTITY(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD1730",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_RIDING_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the physical a ped stands on/is attached to via the same helper as IS_PED_ON_SPECIFIC_VEHICLE/IS_PED_STOPPED (+0x234,+0xb30); with the flag, a type-2 object also gets a bounding-box test. Story scripts test a perschar ped with 0."
}
```
