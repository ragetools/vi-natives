---
ns: MOBILE
confidence: rage.tools exe-behaviour-medium
---
## _GET_MOBILE_PHONE_STATE_FOR_PED

```c
// 0xA0567FFC02A30D36
int _GET_MOBILE_PHONE_STATE_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C135F0",
 "calls": 267,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(Ped) -> int: FUN_144c1fcd0 returns the phone task state (+0x290) or the ped phone component state +0x70 (the field FUN_141c97ae0 sets), else -1; scripts test 0,2,3,9,11,13,14,15 after IS_PED_RUNNING_MOBILE_PHONE_TASK; GET_M fits before GET_NETWORK_TIME_ACCURATE"
}
```
