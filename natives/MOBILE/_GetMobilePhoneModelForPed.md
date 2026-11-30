---
ns: MOBILE
confidence: rage.tools exe-ghidra-medium
---
## _GET_MOBILE_PHONE_MODEL_FOR_PED

```c
// 0xC9C4698B309482AE
Hash _GET_MOBILE_PHONE_MODEL_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C18300",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped)->hash via ped item state; scripts compare result with GET_ENTITY_MODEL of entity in ped's left hand next to _GET_MOBILE_PHONE_STATE_FOR_PED==21, and put it in a phone state request struct",
 "estimate": "MOBILE::_GET_MOBILE_PHONE_MODEL_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> hash: 144c18550 -> 140e29260 (default 1424b20b0, then 1424b1a90(ped,&out) through the ped item state +0x20) returns a model hash; scripts compare it with GET_ENTITY_MODEL of an object together with IS_PED_RUNNING_MOBILE_PHONE_TASK; helpers sit in the 1424bxxxx module of _CAN_PED_USE_MOBILE_PHONE; phone rests on that and one call site"
}
```
