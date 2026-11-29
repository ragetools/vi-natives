---
ns: ENTITY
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
 "estimate": "ENTITY::_BLOCK_FACTION_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, bool) -> 143c36730: adds/removes the hash in a per-entity hash set (142af0ec0, set at +0x10, lock 1492c73e8; deferred through component 0x35). Hash is \"law\" in 28 of 32 calls, toggled together with _ENABLE_DISPATCH_LAW_2; vehicles drop law/0xE70641EC/0x9386EA4C. Same lock as 1DF6. Verb unknown"
}
```
