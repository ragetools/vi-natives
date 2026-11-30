---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _IS_PED_GROUP_ACTIVE

```c
// 0xDC00F71BFBAAAB90
BOOL _IS_PED_GROUP_ACTIVE(Entity group);
```

## Parameters
* **group**:

## Return value

## Research
```json
{
 "rva": "0x04BD0750",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "group handle -> same depth-1 resolve as DOES_GROUP_EXIST (FUN_144be7b90 -> group lookup) != 0; scripts store a created group and recreate it when this returns 0",
 "estimate": "PED::_IS_PED_GROUP_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: takes a group handle (scripts store CREATE_GROUP's result and recreate the group when this returns 0): FUN_145928500 resolves the group (FUN_145928580, or entity +0x60) and returns it only if group+0x12e8 bit 0 is set; DOES_GROUP_EXIST is another handler (0x4bc9780); name must sort below _IS_PED_GROUP_LEADER (0x4bd07b0)"
}
```
