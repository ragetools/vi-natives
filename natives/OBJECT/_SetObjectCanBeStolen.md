---
ns: OBJECT
aliases: ["_SET_OBJECT_ALLOW_STATE_FLAG_3"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_OBJECT_CAN_BE_STOLEN

```c
// 0x86136ED3E98E15B0
void _SET_OBJECT_CAN_BE_STOLEN(Object p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04C16FA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Object (+0x101 bit0) -> ownership/crime flag component shared with SET_VEHICLE_IS_STOLEN/IS_WANTED/_SET_ENTITY_OWNER: sets bit 3 of +0xe0 and fires its change callback, or queues it; dogthief clears it on loot beside SET_VEHICLE_IS_WANTED(obj,0); exact bit meaning a guess | blind second reading: _SET_OBJECT_CAN_BE_LOOTED"
}
```
