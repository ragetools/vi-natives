---
ns: PED
confidence: rage.tools exe-ghidra-medium-official
---
## IS_PED_OPENING_DOOR

```c
// 0xFEFB9B03C69ACE9A
BOOL IS_PED_OPENING_DOOR(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF61E0",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Ped vehicle-entry component (144dd7540) +0x3A bit 2; scripts combine it with IS_PED_EXITING_TRANSPORT / IS_PED_IN_VEHICLE before disabling exit; official name in the window with matching cells",
 "estimate": "PED::IS_PED_OPENING_DOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c06780: ped vehicle-entry component (144dd7540) +0x3a bit 2; scripts combine it with IS_PED_EXITING_TRANSPORT and with IS_PED_IN_VEHICLE before disabling vehicle exit; the GTA V name fits the bracket but the flag's meaning is a guess"
}
```
