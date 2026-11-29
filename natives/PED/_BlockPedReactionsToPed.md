---
ns: PED
confidence: rage.tools estimate low
---
## _BLOCK_PED_REACTIONS_TO_PED

```c
// 0xCB3636BCC4F7AAC1
void _BLOCK_PED_REACTIONS_TO_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC6FA0",
 "calls": 116,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_BLOCK_PED_REACTIONS_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped A, ped B) -> FUN_1439a7ec0 stores B's handle in the first free of 8 slots at +0x6A4 of component FUN_1407ba8d0 (count +0x6C4); removed by 0x8453F121B238CB53 two handlers later; bracket _ATTACH_VOLUME_TO_ENTITY..CAN_PED_HEAR_TARGET_PED; what the list does is unknown"
}
```
