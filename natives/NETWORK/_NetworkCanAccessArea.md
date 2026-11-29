---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_CAN_ACCESS_AREA

```c
// 0xF97551FBB528A0AE
BOOL _NETWORK_CAN_ACCESS_AREA(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C14840",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(int area, int* code) -> 145ab63a0 -> 14093cdc0(area<9, &code, 0): the network access check that walks feature bits 144ead300(1,0x10,0x15..) and returns true only when code==0 (14220d920); scripts pass areas 0 and 3 and fail when 0xE3A8 passed but this did not; GTA V NETWORK_CAN_ACCESS_MULTIPLAYER takes only int*, so a new name; sorts between ARE_HANDLES_THE_SAME and CAN_BAIL"
}
```
