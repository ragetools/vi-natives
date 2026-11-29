---
ns: HUD
confidence: rage.tools estimate low
---
## ADD_VALID_VEHICLE_HIT_HASH

```c
// 0x22FB932ECB86D078
void ADD_VALID_VEHICLE_HIT_HASH(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05140",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "HUD::ADD_VALID_VEHICLE_HIT_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "list-signature,confidence:low: (hash, int): 14259c0c0 adds (or updates) the pair in a 4-entry table at DAT_14ab468c0+0x48; the GTA V name sorts in the bracket (after the compound ADD_s, before ADD_VEG_MODIFIER_SPHERE) and is not taken; GTA V takes one argument, VI two, and the table's use is not read"
}
```
