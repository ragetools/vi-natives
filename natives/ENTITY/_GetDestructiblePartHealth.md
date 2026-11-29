---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_DESTRUCTIBLE_PART_HEALTH

```c
// 0xF7ADED1969731342
float _GET_DESTRUCTIBLE_PART_HEALTH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF080",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_DESTRUCTIBLE_PART_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, index) -> float: same validation as 0x2E1C, then FUN_1438fdb30: FUN_1405d3be0 part, returns |health +0x188|; scripts read it to feed 0x4EC4A0C4EDAF53C4(entity, index, value) with 0x2DE7/0xF5D6 on the same index; must sort below GET_ENTITIES_FROM_PROP_SET, so not GET_ENTITY_*"
}
```
