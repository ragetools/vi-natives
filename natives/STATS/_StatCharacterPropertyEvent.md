---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_CHARACTER_PROPERTY_EVENT

```c
// 0xEBAF6C9480F85AE3
void _STAT_CHARACTER_PROPERTY_EVENT(int p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04463B50",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STAT_CHARACTER_PROPERTY_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: same message-post shape as 0x0219 with 3 ints: scripts pass (p0->f_14, attribute hash, value) with 0x9C0E774C weight, 0xBA36579A muscle, 0xE391E9E5 FOCUS, beside _SET_STAMINA/_HEALTH_RECHARGE_MULTIPLIER; sorts after 0x0219's name inside START_SHAPE_TEST_SWEPT_SPHERE..STAT_ID_GET_BOOL"
}
```
