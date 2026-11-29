---
ns: MISC
confidence: rage.tools estimate low
---
## _SCHEDULE_ASYNC_REQUEST

```c
// 0xDA34BB10F77B476C
Any _SCHEDULE_ASYNC_REQUEST(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A8DB90",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_SCHEDULE_ASYNC_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (byte kind, object, int) -> Task: 144aa47c0 fetches the thread's 0x9a9b4636d190295c object, 142b2fdf0 queues a 0x50-byte request in DAT_14a922dc8 (next to the byte-keyed map DAT_14a922da8 and bitset DAT_147bd6178 that 0xE92A63AAFC1B8176 writes); scripts await the Task and read a 16-byte id from its result; kind 6 or a byte field, int 44831; bracket ROLL_UP_WINDOW..SET_AIRCRAFT; wor"
}
```
