---
ns: POPULATION
aliases: ["_SET_ALLOWED_EVENT_RESPONSE_PARAMS"]
confidence: rage.tools estimate low
---
## _SET_AMBIENT_POPULATION_OVERRIDE

```c
// 0xFF04DAC2F12D72B5
void _SET_AMBIENT_POPULATION_OVERRIDE(int p0, int p1, int p2, int p3, int p4, float p5);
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
 "estimate": "POPULATION::_SET_AMBIENT_POPULATION_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "(id, id, index, int, int, value): fills a request struct with two 29-bit ids and values via helpers shared with _ADD_AMBIENT_AVOIDANCE_RESTRICTION and submits it via FUN_143b6f6e0; prison scripts pass (0,0,0,0,0,x)"
}
```
