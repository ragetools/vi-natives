---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_FRIENDLY_WITH_PED

```c
// 0x3FC6097E26843D85
BOOL _IS_FRIENDLY_WITH_PED(Entity p0, Entity p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BCF7A0",
 "calls": 10,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "pedA, pedB, bool, bool -> FUN_144fe0120: true if same group, same relationship group (FUN_1401331f0/FUN_1401337d0), same relationship-group registry record via ped+0x128, or relationship table value 1/2 (<300 entries), etc.; scripts call it right after SET_PED_RELATIONSHIP_GROUP_HASH(ped, ...) with (ped, PLAYER_PED_ID, 1, 1)"
}
```
