---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_ALLOWED_EVENT_RESPONSE_PARAMS

```c
// 0xFF04DAC2F12D72B5
void _SET_ALLOWED_EVENT_RESPONSE_PARAMS(int p0, int p1, int p2, int p3, int p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x04505FB0",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_ALLOWED_EVENT_RESPONSE_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id,id,int,int,int,int) -> FUN_144512ab0: two 29-bit ids, FUN_1450f80c0(p3), FUN_141742d90(p4)/FUN_141742ba0(p5) fill a request struct submitted by FUN_143b6f6e0; prison missions pass (0,0,0,0,0,x) beside 0xCC94A82A03884C23 (police ignore); subsystem unknown, placeholder that sorts"
}
```
