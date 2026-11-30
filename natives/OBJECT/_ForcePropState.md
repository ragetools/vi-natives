---
ns: OBJECT
aliases: ["_FORCE_DYNAMIC_ENTITY_STATE"]
confidence: rage.tools estimate low
---
## _FORCE_PROP_STATE

```c
// 0x3C83482294263CEA
void _FORCE_PROP_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C13110",
 "calls": 143,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_FORCE_PROP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, hash) -> 144c20260: gets/creates the entity state component (144c1cb30), sets dirty bit 8 at +0x298 and stores the hash (resolved through map 1492ab2d8 when it names a set) at +0x238; scripts pass Hash(\"none\") or state hashes after 0x765B."
}
```
