---
ns: TASK
aliases: ["_CLEAR_ITEM_INTERACTION_SECONDARY"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_CLEAR_ITEM_INTERACTION_SECONDARY

```c
// 0xB35C06B9018A1F95
Entity _TASK_CLEAR_ITEM_INTERACTION_SECONDARY(Ped p0, BOOL immediately, BOOL dropItem);
```

## Parameters
* **p0**:
* **immediately**:
* **dropItem**:

## Return value

## Research
```json
{
 "rva": "0x044BD150",
 "calls": 27,
 "arg_cells": 4,
 "return_cells": 2,
 "evidence": "ped item interaction (helpers shared with _TASK_CLEAR_ITEM_INTERACTION and _DESTROY_MOBILE_PHONE_FOR_PED); b2 detaches the held item as a pickup and returns its entity; scripts call it right after _TASK_CLEAR_ITEM_INTERACTION / phone task clears",
 "estimate": "TASK::_CLEAR_ITEM_INTERACTION_SECONDARY",
 "estimate_confidence": "medium",
 "estimate_evidence": "bracket: FUN_1444f79c0(out, ped, b1, b2): ped item interaction via FUN_140d6b730(+0x9C), b2 writes an item entity to out (FUN_14308b9d0, twin of the FUN_14308b920 used by 0x32E3), b1 ends it now (FUN_14573c3b0) else FUN_145712dc0(.,7); scripts always call it beside 0x32E3 (_TASK_CLEAR_ITEM_INTERACTION) with (ped,1,0); sorts just before it in the CLEAR_ run; SECONDARY is a guess for the second item"
}
```
