---
ns: INTERIOR
aliases: ["_GET_ENTITY_FROM_INTERIOR"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_ENTITIES_OF_INTERIOR_ENTITY_SET

```c
// 0xE981890A1D04A3A6
Any _GET_ENTITIES_OF_INTERIOR_ENTITY_SET(int interior, Hash entitySetName);
```

## Parameters
* **interior**:
* **entitySetName**:

## Return value

## Research
```json
{
 "rva": "0x03E85420",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves interior handle in pool 149e576c8, finds entity set by hash (shared with ACTIVATE/IS_INTERIOR_ENTITY_SET_ACTIVE), collects the set's entities into a script array. Scripts call it with GET_INTERIOR_AT_COORDS and a set hash after IS_INTERIOR_ENTITY_SET_ACTIVE.",
 "estimate": "INTERIOR::_GET_ENTITY_FROM_INTERIOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interior handle, hash) -> handle: interior pool DAT_149e576c8, list at +0xfc/+0x100 searched for the hash (141425530), object +0xc8 -> 142663890 -> 140aeb590 pool DAT_14abc47d8 -> script handle; used with GET_INTERIOR_AT_COORDS, IS_VALID_INTERIOR, SET_ENTITY_VISIBLE; sorts between _GET_ELEMENTS_OF_OUTFIT and _GET_ENTITY_FROM_ITEM"
}
```
