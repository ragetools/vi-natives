---
ns: PED
confidence: rage.tools estimate low
---
## IS_PED_INCAPACITATED

```c
// 0x2BFDD4D201674F42
BOOL IS_PED_INCAPACITATED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD4730",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::IS_PED_INCAPACITATED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CPed (FUN_14526e340) -> FUN_14526f780(+0x9c) -> FUN_145451d80, bit 4 of byte +0x41; scripts test it beside WAS_PED_KNOCKED_OUT when counting usable peds; RDR2 name sorts right after IS_PED_IN_COMBAT; the flag's meaning is not read"
}
```
