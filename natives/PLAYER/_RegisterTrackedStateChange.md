---
ns: PLAYER
aliases: ["_REGISTER_UNUSED_STORY_TIME_EVENT"]
confidence: rage.tools estimate low
---
## _REGISTER_TRACKED_STATE_CHANGE

```c
// 0x52BAA7CC38F38D5B
void _REGISTER_TRACKED_STATE_CHANGE(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505370",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_REGISTER_TRACKED_STATE_CHANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: the handler body is empty in this build. Five story000 calls pass a state field's new value right after its change callback runs; name guessed from that use."
}
```
