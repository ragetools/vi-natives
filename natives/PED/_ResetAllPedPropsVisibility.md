---
ns: PED
aliases: ["_RESET_ALL_ATTACHED_PROPS"]
confidence: rage.tools estimate low
---
## _RESET_ALL_PED_PROPS_VISIBILITY

```c
// 0xCAFC7CEBDD4BECF4
void _RESET_ALL_PED_PROPS_VISIBILITY(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11BD0",
 "calls": 32,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_ALL_PED_PROPS_VISIBILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped): clears the +0x53 bit 0x40 that 0x4C1B sets when the ped task item matches and calls 141d0b690(comp, 2 = script module) on every attached object; scripts call it on PLAYER_PED_ID in the cleanup after 0x4C1B."
}
```
