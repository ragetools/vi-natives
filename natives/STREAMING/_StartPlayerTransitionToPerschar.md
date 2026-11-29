---
ns: STREAMING
confidence: rage.tools estimate low
---
## _START_PLAYER_TRANSITION_TO_PERSCHAR

```c
// 0x4FE0642E29F94E2F
void _START_PLAYER_TRANSITION_TO_PERSCHAR(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04462F30",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_START_PLAYER_TRANSITION_TO_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&{pos, pos, perschar model name +0x28, float +0x30, bytes +0x34/+0x35, flags +0x38}): refused while switching or when +0x3c == 3, 14265b230 sets switch state 1 with flags OR 0x100; gamemodes.story000 fills it with a perschar model and flags 0x10200; words invented, order after 0x0D8A"
}
```
