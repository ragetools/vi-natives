---
ns: HUD
confidence: rage.tools estimate low
---
## _STATUS_SET_ACTIVE

```c
// 0xB42B7EB3D84B4BCD
void _STATUS_SET_ACTIVE(int p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464E20",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "HUD::_STATUS_SET_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14447bdc0 accepts only hash 0xBD879435, 0x36797AA3 or 0, then 1458db660(hash, enable and hash!=0); scripts call (hash, 1, p0->f_138) and (0, 0, -1) beside databinding and blip code; must sort between 0x382F and STOP_PLAYER_SWITCH; word is a guess"
}
```
