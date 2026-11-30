---
ns: LAW
aliases: ["_HAS_PED_ENTERED_LAW_AREA"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _HAS_PED_RECENT_LAW_DISPATCH_NEARBY

```c
// 0x2C0DA863D96CBF7C
BOOL _HAS_PED_RECENT_LAW_DISPATCH_NEARBY(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E89090",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Takes the ped's position (needs its law component) and tests the law dispatch list (callee shared with _CREATE_LAW_DISPATCH_RESPONSE_FOR_COORDS) for an entry within a tuned time and radius; scripts enter Combat when wanted or this holds. | third blind reading agrees: _HAS_PED_GOT_NEARBY_LAW_DISPATCH"
}
```
