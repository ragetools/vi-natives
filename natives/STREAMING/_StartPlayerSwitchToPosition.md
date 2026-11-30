---
ns: STREAMING
aliases: ["_START_PLAYER_TRANSITION_TO_PERSCHAR"]
confidence: rage.tools estimate low
---
## _START_PLAYER_SWITCH_TO_POSITION

```c
// 0x4FE0642E29F94E2F
void _START_PLAYER_SWITCH_TO_POSITION(Any p0);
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
 "estimate": "STREAMING::_START_PLAYER_SWITCH_TO_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "Struct {pos, pos, perschar model +0x28, float +0x30, bytes +0x34/+0x35, flags +0x38}: refused while switching or when +0x3c == 3; 14265b230 starts switch state 1 with flags | 0x100; one story000 caller"
}
```
