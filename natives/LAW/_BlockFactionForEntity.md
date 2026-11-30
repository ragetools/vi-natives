---
ns: LAW
confidence: rage.tools estimate low
---
## _BLOCK_FACTION_FOR_ENTITY

```c
// 0x8E362010C40045F2
void _BLOCK_FACTION_FOR_ENTITY(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C05D70",
 "calls": 46,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "LAW::_BLOCK_FACTION_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, faction hash, bool): adds or removes the hash in the per-entity set of the crimes component (fns shared with _ABSOLVE_PED_CRIMES/_SET_ENTITY_FACTION). Scripts pass Hash(\"law\") next to _ENABLE_DISPATCH_LAW_2."
}
```
