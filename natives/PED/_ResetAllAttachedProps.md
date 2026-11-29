---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_ALL_ATTACHED_PROPS

```c
// 0xCAFC7CEBDD4BECF4
void _RESET_ALL_ATTACHED_PROPS(Entity p0);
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
 "estimate": "PED::_RESET_ALL_ATTACHED_PROPS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): clears the +0x53 bit 0x40 that 4C1B sets when the ped task item matches, and calls 141d0b690(comp, 2) on every attached object; sorts before FF89 and RESET_ENTITY_ALPHA"
}
```
