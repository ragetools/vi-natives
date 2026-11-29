---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_TOTAL_OF_TERRITORY_STAT

```c
// 0x7DFC3475D2052D4E
void _SET_TOTAL_OF_TERRITORY_STAT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C165D0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(compound hash, kind 6..10, int) -> 142afa8b0: get-or-create compound record, jump table on kind-6 writes +0x8/+0xc/+0x10/+0x14, the fields the first-pass getter 0xE7175C2A1C48FDFE (_GET_TOTAL_OF_TERRITORY_STAT, kinds 6/8/9/10) reads; scripts write kind 9 = _GET_SECONDS_SINCE_BASE_YEAR; named as that getter's setter; SET_TIMECYCLE_MODIFIER_STRENGTH < SET_TOTAL < SET_TRACKED"
}
```
