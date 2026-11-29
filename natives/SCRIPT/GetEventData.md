---
ns: SCRIPT
confidence: rage.tools exe-behaviour+list
---
## GET_EVENT_DATA

```c
// 0xB43C52820BB931FC
int GET_EVENT_DATA(int p0, int p1, Any* p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x029CC370",
 "calls": 550,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(group i32, index i32, struct*, size) under the script lock: FUN_1429ce0d0 picks one of 9 event-group pools (switch 0..8) and the thread's u16 event index at +0x94/+0x98, then vtable+0x38 copies size bytes into the struct; 550 calls all `if (B43C(p1,p2,&local,N) != 0) return` with N = byte sizes 1..240; returns a status (5 = no such event, 0 = ok), not GTA V's BOOL; no bracket (unsorted SCRIPT blo"
}
```
