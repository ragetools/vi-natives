---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_UNUSED_STORY_TIME_EVENT

```c
// 0x52BAA7CC38F38D5B
void _REGISTER_UNUSED_STORY_TIME_EVENT(Any p0);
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
 "estimate": "PLAYER::_REGISTER_UNUSED_STORY_TIME_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> void: the handler body is empty in this build; five calls in story000 pass the new value of a state field right after invoking its change callback; nothing to read, the name only satisfies the bracket after 0x0E60 and before 0xC450"
}
```
