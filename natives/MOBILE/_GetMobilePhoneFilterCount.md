---
ns: MOBILE
confidence: rage.tools estimate low
---
## _GET_MOBILE_PHONE_FILTER_COUNT

```c
// 0x7ADC4412C0653115
unsigned int _GET_MOBILE_PHONE_FILTER_COUNT();
```

## Return value

## Research
```json
{
 "rva": "0x04C135A0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MOBILE::_GET_MOBILE_PHONE_FILTER_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: no args -> 1424bc760: ushort DAT_1476139c8, the count of the 16-byte array DAT_1476139c0 (1424bc6d0 bounds-checks it) beside the phone blackboard key DAT_1476139b8 (0x9969); gamemodes adds one entry {0x82A29997, i} per index before building the 0x19A0/94DE options; sorts just before _GET_MOBILE_PHONE_STATE_FOR_PED; noun a guess"
}
```
