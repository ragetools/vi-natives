---
ns: NETWORK
confidence: rage.tools estimate low
---
## _START_TEXTURE_REQUEST_ASYNC

```c
// 0x6321D48241F15CF0
Any _START_TEXTURE_REQUEST_ASYNC(int p0, int p1, Any p2, int p3);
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
 "rva": "0x04C17B10",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "NETWORK::_START_TEXTURE_REQUEST_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id, int type, i64, int await-context) -> Task: 144c189f0 allocates a 0x160-byte async operation (vtable 0x1466fdf70, class 0x1c41ef26), stores id +0x14c and type +0x154, start time +0x150; type 0xAF0FF55E / 0x52B6B041 select validators 1440ec130 / 1440ec0c0 on the id; waits on service DAT_14aad5e08 with a tunable timeout (hash 0xB4568774, default 10000 ms); returns the script "
}
```
