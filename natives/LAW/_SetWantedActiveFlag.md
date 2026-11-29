---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_ACTIVE_FLAG

```c
// 0xC2F0F59F0FE34DE2
void _SET_WANTED_ACTIVE_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91A00",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_ACTIVE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool): FUN_143e95590 resolves the incident and, if +0x2b58 == 1, FUN_142f522c0 sets bit 32 of +0xb240 and, when enabling with +0xb242 & 0x20 and response level +0xb268 <= 2, calls FUN_14595d420(inc, 0); in the incident run between SET_TIME_SCALE and _SET_WEATHER_TYPE_FROZEN"
}
```
