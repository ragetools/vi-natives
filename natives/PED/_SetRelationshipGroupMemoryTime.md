---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _SET_RELATIONSHIP_GROUP_MEMORY_TIME

```c
// 0x33850F3023300CD0
void _SET_RELATIONSHIP_GROUP_MEMORY_TIME(Hash group, float time);
```

## Parameters
* **group**:
* **time**:

## Research
```json
{
 "rva": "0x04BDB510",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Finds the relationship group by hash in the table SET_RELATIONSHIP_GROUP_AFFECTS_WANTED_LEVEL uses and stores the float in it. Scripts pass 28800.0 or 60000.0 right after SET_RELATIONSHIP_GROUP_AFFECTS_WANTED_LEVEL.",
 "estimate": "PED::_SET_RELATIONSHIP_GROUP_MEMORY_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash,float): FUN_144bdf610 finds the relationship group in DAT_14a9e9058 (+0x78/+0x80 hash chain, the table SET_RELATIONSHIP_GROUP_AFFECTS_WANTED_LEVEL uses) and FUN_1424d1330 stores the float at group+0x10+0x199a4; values 28800, 60000, 15000, 20 set right after _CREATE_GUARD_ZONE_FOR_ENTITY / AFFECTS_WANTED_LEVEL on the same group; sorts after SET_RELATIONSHIP_GROUP_AFFECTS"
}
```
