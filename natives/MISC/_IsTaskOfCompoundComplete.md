---
ns: MISC
aliases: ["_IS_TERRITORY_FEATURE_UNLOCKED"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_TASK_OF_COMPOUND_COMPLETE

```c
// 0x2F2C2DDB1F188FC5
BOOL _IS_TASK_OF_COMPOUND_COMPLETE(Hash compound, Hash task);
```

## Parameters
* **compound**:
* **task**:

## Return value

## Research
```json
{
 "rva": "0x03C0F080",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "142afa460 task entry of the compound, 142afa550 task definition; returns definition target ushort +0x10 <= entry progress ushort[0]; shares 142afa010 with _GET_COMPOUND_NUM_COMPLETED_TASKS",
 "estimate": "MISC::_IS_TERRITORY_FEATURE_UNLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, hash) -> 142afa460 compound record, 142afa550(compound, hash) item; returns item ushort +0x10 <= compound ushort [0] (a level reached); literal compound \"compoundkingfishersbreedingcamp\"; same bracket and order as D862 < 2F2C < CD56"
}
```
