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
 "estimate_evidence": "Ped (type 3) -> animal component (144fab120) int +0xec == 0 (a class field). Scripts call it after IS_ENTITY_A_PED && GET_IS_ANIMAL and OR it with GET_IS_PREDATOR/0x78CF/0x386E; class noun is a guess."
}
```
