---
ns: LAW
aliases: ["_EVALUATE_CONDITION"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_CRIME_SEVERITY

```c
// 0x0278580BE56C28AC
int _GET_CRIME_SEVERITY(Hash crimeHash, Ped perpetrator, Entity victim, Entity p3);
```

## Parameters
* **crimeHash**:
* **perpetrator**:
* **victim**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E931A0",
 "calls": 25,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "145B91C60 resolves the ped and two entities and evaluates the crime definition found by hash in table 0x1498F7FB8 (0xB28-byte records), returning an int level; copscatter keeps the crime with the higher level, shared.cs sets max wanted 6 when it returns 6.",
 "estimate": "MISC::_EVALUATE_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, entity, entity, entity) -> int: FUN_145b91c60 resolves the three entities (CPed FUN_14526e340, else generic FUN_140350170) and FUN_141da5d80 builds an evaluator (FUN_141152fa0, vtable 0x1463b8128), runs it (FUN_145b64e10) and returns its +0xb0 result; copscatter compares two results to keep the higher; between DEACTIVATE_INTERIOR_ENTITY_SET and GET_CURRENT_LANGUAGE"
}
```
