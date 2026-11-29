---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_GROUP_ACTIVE

```c
// 0xDC00F71BFBAAAB90
BOOL _IS_PED_GROUP_ACTIVE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD0750",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_GROUP_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: takes a group handle (scripts store CREATE_GROUP's result and recreate the group when this returns 0): FUN_145928500 resolves the group (FUN_145928580, or entity +0x60) and returns it only if group+0x12e8 bit 0 is set; DOES_GROUP_EXIST is another handler (0x4bc9780); name must sort below _IS_PED_GROUP_LEADER (0x4bd07b0)"
}
```
