---
ns: ENTITY
aliases: ["_REMOVE_ASSET_WITH_KEY"]
confidence: rage.tools estimate low
---
## _REMOVE_GUID_ENTITY_WITH_KEY

```c
// 0xA60E381EC1A27E66
void _REMOVE_GUID_ENTITY_WITH_KEY(Any* p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04460D70",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_REMOVE_GUID_ENTITY_WITH_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "Same Guid->id conversion (145335670) and key mix with the extra 64-bit value as 0x87B3, then 142b38190 releases the request; shared.cs pairs it with 0x87B3"
}
```
