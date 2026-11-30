---
ns: MISC
aliases: ["SET_FOG_LEVEL"]
confidence: rage.tools estimate low
---
## _FADE_IN_TIMED_SCRIPT_EFFECT

```c
// 0x8D8F3FA93F9BF140
void _FADE_IN_TIMED_SCRIPT_EFFECT(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E84040",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_FADE_IN_TIMED_SCRIPT_EFFECT",
 "estimate_confidence": "low",
 "estimate_evidence": "Callee writes seconds*1000 into two globals (duration, remaining at 14ab46498/c) and target 1.0 at 14ab464a0; sibling 2AD2 writes target 0.0. Script wrapper passes ms*0.001. A timed fade toward 1; the faded system is unknown."
}
```
