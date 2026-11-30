---
ns: MOBILE
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_MOBILE_PHONE_FILTER_COUNT

```c
// 0x7ADC4412C0653115
int _GET_MOBILE_PHONE_FILTER_COUNT();
```

## Return value

## Research
```json
{
 "rva": "0x04C135A0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "no args -> ushort DAT_1476139c8, the count of the 16-byte array DAT_1476139c0 beside the phone blackboard key DAT_1476139b8 (0x9969); gamemodes loops over it to build the list whose entries 0x7657 applies. | third blind reading agrees: _GET_MOBILE_PHONE_CAMERA_FILTER_COUNT"
}
```
