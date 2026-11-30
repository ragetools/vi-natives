---
ns: PED
aliases: ["_INCAPACITATION_IS_PED_DOWN"]
confidence: rage.tools estimate low
---
## _IS_PED_KNOCKED_DOWN

```c
// 0xD9AFB32292EBFD3B
BOOL _IS_PED_KNOCKED_DOWN(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF0D0",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_KNOCKED_DOWN",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> move component (slot 0x2c) true when +0x16c < 0 or state hash +0x16f0 == 0xCB033DBF; scripts OR it with IS_PED_RAGDOLL, IS_PED_FALLING_OVER, IS_PED_BEING_STUNNED to skip a ped that is down; exact state guessed"
}
```
