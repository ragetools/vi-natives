---
ns: ENTITY
confidence: rage.tools exe-ghidra-medium
---
## _GET_PHYSICAL_ENTITY_OF_PINNED_MAP_ENTITY

```c
// 0x263380AB316081AC
Entity _GET_PHYSICAL_ENTITY_OF_PINNED_MAP_ENTITY(int mapEntity);
```

## Parameters
* **mapEntity**:

## Return value

## Research
```json
{
 "rva": "0x03C0BF80",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "Like _GET_PINNED_MAP_ENTITY (record type 4, object pool) but returns the entity linked through a component (+0xc id). clubpromoter calls it on the result of _PIN_MAP_ENTITY_BY_GUID once IS_MAP_ENTITY_PINNED is true.",
 "estimate": "ENTITY::_GET_PHYSICAL_ENTITY_OF_PINNED_MAP_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (map entity id) -> entity: like _GET_PINNED_MAP_ENTITY (143c21bb0 record type 4, object pool) but returns the entity linked through component DAT_1492d79dc (+0xc id -> 1421be4e0); called only after IS_MAP_ENTITY_PINNED; sorts between 0x277B and _GET_PINNED_MAP_ENTITY"
}
```
