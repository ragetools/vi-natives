---
ns: PED
aliases: ["_0xF380A6478D1C5B1B"]
confidence: rage.tools estimate low
---
## _GET_PED_SLOT_ITEM_INTERACTION_STATE

```c
// 0xF380A6478D1C5B1B
int _GET_PED_SLOT_ITEM_INTERACTION_STATE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A852A0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_SLOT_ITEM_INTERACTION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "ped component (14520f7a0) int +0x1C4, else 1 when the ped's slot-0 weapon item can start item interaction 0xd5; scripts check 0/1 while holding weapon 0x74FBF8D2 and vehicletip waits for 5; noun guessed"
}
```
