---
ns: ENTITY
aliases: ["_GET_ENTITY_IS_TYPE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_ENTITY_ITEM_HAS_FLAGS

```c
// 0x06E02A93249AE9DD
BOOL _GET_ENTITY_ITEM_HAS_FLAGS(Entity p0, Any flags);
```

## Parameters
* **p0**:
* **flags**:

## Return value

## Research
```json
{
 "rva": "0x03C0A1E0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "142084d30: 144fa4df0 reads the 64-bit item flags at component 144fa4e80 +0x120 (or the item database fallback); true when every mask bit is set. Masks 0x4000000/0x20000000, used alongside IS_ENTITY_A_PED.",
 "estimate": "ENTITY::_GET_ENTITY_IS_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, 64-bit mask) -> 142084d30: 144fa4df0 reads component 144fa4e80 +0x120 flags; true when all mask bits are set. Masks 0x4000000/0x20000000, used as an alternative to IS_ENTITY_A_PED"
}
```
