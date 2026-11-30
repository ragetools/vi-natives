---
ns: MOBILE
aliases: ["_GET_PED_INTERACTION_STATE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_MOBILE_PHONE_ITEM_INTERACTION_FOR_STATE

```c
// 0x1DC671CA5DD91A31
Hash _GET_MOBILE_PHONE_ITEM_INTERACTION_FOR_STATE(Ped p0, int phoneState);
```

## Parameters
* **p0**:
* **phoneState**:

## Return value

## Research
```json
{
 "rva": "0x04C18280",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped,state)->u32 via 14093e180, shared with _SET_MOBILE_PHONE_STATE_FOR_PED: remaps 9/30/31->0, 10->1, state 5 reads the active interaction's id, else searches a table for a class 0xb0220d24 entry. Scripts pass 4/7 and feed it to CAN_START_ITEM_INTERACTION. | adjudicated (new)"
}
```
