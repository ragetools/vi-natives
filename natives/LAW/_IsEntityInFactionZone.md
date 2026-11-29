---
ns: LAW
confidence: rage.tools estimate low
---
## _IS_ENTITY_IN_FACTION_ZONE

```c
// 0x5AF525F1D06C8F78
BOOL _IS_ENTITY_IN_FACTION_ZONE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1B100",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_IS_ENTITY_IN_FACTION_ZONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 142081f50: entity -> 140c28fd0(hash, entity, 0x1ffff) on the same zone component as 0xDF23, mask table DAT_14abb6918; every call passes 0x11CA4541 = \"law\""
}
```
