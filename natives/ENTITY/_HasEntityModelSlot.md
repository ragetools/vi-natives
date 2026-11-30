---
ns: ENTITY
aliases: ["_HAS_TRACKED_COUNT_EXCEEDED_FOR_ENTITY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _HAS_ENTITY_MODEL_SLOT

```c
// 0x93B20676CEE6B075
BOOL _HAS_ENTITY_MODEL_SLOT(Entity p0, int index);
```

## Parameters
* **p0**:
* **index**:

## Return value

## Research
```json
{
 "rva": "0x03C0D4F0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves entity, looks up model-keyed table entry, returns index < count at +0xC. Script loops i 0..2 until it returns false. Noun a guess. | third blind reading agrees: _HAS_SLOT_IN_ENTITY_CONTAINER"
}
```
