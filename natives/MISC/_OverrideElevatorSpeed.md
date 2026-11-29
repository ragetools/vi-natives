---
ns: MISC
confidence: rage.tools estimate low
---
## _OVERRIDE_ELEVATOR_SPEED

```c
// 0x51F5238905C9A639
void _OVERRIDE_ELEVATOR_SPEED(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A0B0",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_OVERRIDE_ELEVATOR_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1e120: elevator instance +0xc0 = float arg; values 0, 0.001, 0.6, 1.87, 2.8, 3.0, 5.0, 8.0 per elevator; reader of +0xc0 not traced, SPEED is a guess"
}
```
