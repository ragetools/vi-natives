---
ns: ENTITY
aliases: ["_GET_ENTITY_FORWARD_VECTOR_YX"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_ENTITY_RIGHT_VECTOR

```c
// 0x7704EFEB6CA5CF55
Vector3 _GET_ENTITY_RIGHT_VECTOR(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0A6D0",
 "calls": 156,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "145dab110 normalises matrix row +0x40 of the fwEntity (a row beside the one GET_ENTITY_FORWARD_VECTOR reads). Scripts add it and GET_ENTITY_FORWARD_VECTOR each scaled to entity coords as a side offset.",
 "estimate": "ENTITY::_GET_ENTITY_FORWARD_VECTOR_YX",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among GET_ENTITY_MODEL < GET_ENTITY_POPULATION_TYPE < GET_ENTITY_PROOFS < GET_ENTITY_QUATERNION < GET_ENTITY_FORWARD_VECTOR_YX < GET_ENTITY_ROTATION_VELOCITY < GET_ENTITY_ROTATION < GET_ENTITY_SCRIPT < GET_ENTITY_SPEED_VECTOR; "
}
```
