---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_LAST_DAMAGE_AMOUNT_BY_TYPE

```c
// 0x0576C0D444F18393
float _GET_LAST_DAMAGE_AMOUNT_BY_TYPE(Entity p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A83DD0",
 "calls": 19,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, damageHash, maxAgeMs) -> float: 145a799e0 walks the damage history (+0x370 count, 0x58 entries), matches entry+0x1c to the hash and age (entry+0x30 via 144dc06c0) within the limit, returns entry+0x34; scripts test 9 hashes within 3500 ms or one within 300; bracket GET_LANDING_GEAR_STATE..GET_LAST_DRIVEN_VEHICLE"
}
```
