---
ns: EVENT
aliases: ["_FIRE_TARGETED_WORLD_EVENT"]
confidence: rage.tools estimate low
---
## _EMIT_EVENT_WITH_PARAMS_D

```c
// 0x17CA47EA4F65C03E
void _EMIT_EVENT_WITH_PARAMS_D(int p0, int p1, int p2, int p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044BE030",
 "calls": 18,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "EVENT::_EMIT_EVENT_WITH_PARAMS_D",
 "estimate_confidence": "low",
 "estimate_evidence": "dispatcher 1444f6d10 with builder 141d85980; scripts send 0xC40A8FEC with award hashes right after an awards call, and 0x8F9EDE46 from shared.cs"
}
```
