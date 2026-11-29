---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_IS_LARGE_ANIMAL

```c
// 0xCE42637BF7010096
BOOL _GET_IS_LARGE_ANIMAL(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B310",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_LARGE_ANIMAL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 145daae30: animal component 144fab120 +0xec == 0. OR-ed with GET_IS_PREDATOR, 78CF and 386E; between 78CF and GET_IS_PREDATOR"
}
```
