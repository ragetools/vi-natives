---
ns: PED
confidence: rage.tools exe-behaviour+list-medium
---
## SET_PED_CAN_BE_INCAPACITATED

```c
// 0x2753BEA2BB08AA07
void SET_PED_CAN_BE_INCAPACITATED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7F70",
 "calls": 254,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "RDR2 name, sorts in the packet bracket; (ped, bool) writes +0x124 of component 0x15 (FUN_145049640, created on demand), the component RDR2's SET_PED_INCAPACITATION_FLAGS handler (4bd8b40) also edits; refuses to enable while a linked player entity is set; called (ped,0) with D428 and 07C5 on scripted peds; conflicts with model-verified SET_PED_CAN_BE_DRAGGED_OUT at 4bd8070, which would need a SET_P"
}
```
