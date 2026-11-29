---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_KEYED_STATE

```c
// 0xC15ACC90F5FD6D94
int _GET_KEYED_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B4B0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_KEYED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key hash) -> state hash from swiss table DAT_1475289b8/c0 (with c8/d0, e0): the getter of 0xD8D86CF6 (low _SET_LIGHTS_GROUP_STATE), whose 141616c90 checks the same table (1423d3240) and posts message 0x262; scripts do if get(0x1539CF0A) == 0xCAFC2863 then set(0x1539CF0A, 0x2A8F5E5F); noun unknown, LIGHTS cannot sort before GET_LAST_ENTITY_TO_DAMAGE_ENTITY"
}
```
