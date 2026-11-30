---
ns: NETWORK
confidence: rage.tools exe-ghidra-consensus-3
---
## _NETWORK_IS_SIGNED_IN_FOR_ACCESS_AREA

```c
// 0xE3A87DD4FB9152ED
BOOL _NETWORK_IS_SIGNED_IN_FOR_ACCESS_AREA(int area, Any* outCode);
```

## Parameters
* **area**:
* **outCode**:

## Return value

## Research
```json
{
 "rva": "0x04C15200",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(int area, int* code) -> 145ab6390: local user index (>=4 -> true code 1), per-user sign-in state (code 7), privilege vfunc +0x40(user,0xd) (code 0xb), area 6 extra checks; gamemodes pairs it with _NETWORK_CAN_ACCESS_AREA. | third blind reading agrees: _NETWORK_IS_PRIVILEGED_TO_ACCESS_AREA"
}
```
