---
ns: EVENT
confidence: rage.tools estimate low
---
## _DOES_INTELLIGENCE_HAVE_EVENT_TRACKERS

```c
// 0x8E6BEA54E2E4BB72
BOOL _DOES_INTELLIGENCE_HAVE_EVENT_TRACKERS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C07730",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "EVENT::_DOES_INTELLIGENCE_HAVE_EVENT_TRACKERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed) -> bool: true when any of +0xbf0/+0xbf8/+0xc00/+0xc08 of component 144fdf400 is set (the indexed form is 2AD8); gamemodes.story000; name forced by order as for 2AD8"
}
```
