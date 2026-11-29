---
ns: PED
confidence: rage.tools estimate low
---
## _GET_ITEMSLOT_KIT_FOR_PED

```c
// 0x8822848B713C385E
int _GET_ITEMSLOT_KIT_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E86040",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_ITEMSLOT_KIT_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, slotHash) -> hash: appearance component 7 (1450a16e0), 143997f50 finds the slot entry, returns entry +8; the bracket GET_ITEMSET_SIZE..GET_JURISDICTION* leaves no natural noun"
}
```
