---
ns: MISC
aliases: ["_ADD_AUDIO_EVENT_WITH_ARGS"]
confidence: rage.tools estimate low
---
## _ACTIVITY_SEND_EVENT_WITH_ARGS

```c
// 0xF03D6B0B7AB5351B
void _ACTIVITY_SEND_EVENT_WITH_ARGS(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF07D0",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_ACTIVITY_SEND_EVENT_WITH_ARGS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144c109d0 walks a boxed script object[] (int, float, bool, HashString, Rage.fwLocalisedStringScript) into a value list and passes it with both hashes to FUN_142f72ad0, the same registry as 0xBC14/0xED6B; scripts send (0x571BDCE9, event, args)"
}
```
