---
ns: PED
aliases: ["_SHUTDOWN_PED_ACTIVE_INTERACTION"]
confidence: rage.tools estimate low
---
## _SET_PED_INTERACTION_ABORTED

```c
// 0xD26887942AEDDDC6
void _SET_PED_INTERACTION_ABORTED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C16BE0",
 "calls": 111,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_INTERACTION_ABORTED",
 "estimate_confidence": "low",
 "estimate_evidence": "143c23290: ped's interaction component (shared with CAN_START_ITEM_INTERACTION) frees the 0x1350-byte active interaction at +0x110, releases the target's slot and clears +0x540 and bit 10; scripts call it when 0x2242CB248FB41555(ped) is a given state, before retasking"
}
```
