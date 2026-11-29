---
ns: HUD
confidence: rage.tools estimate low
---
## _GET_MESSAGE_REQUEST_STATUS

```c
// 0x333B03B7D4BE2E66
unsigned int _GET_MESSAGE_REQUEST_STATUS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BF050",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "HUD::_GET_MESSAGE_REQUEST_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1413905e0(type, id) -> FUN_141390620(DAT_149e249b0, ...): per-type counters +0x250/+0x288 return 6 (not issued), 4 (done) or 0 (pending); scripts poll types 3/11/12 and call 0x028F(type,id) to cancel when != 6; ids come from the 0x44c1xxx post natives; noun a guess"
}
```
