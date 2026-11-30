---
ns: EVENT
aliases: ["_DOES_INTELLIGENCE_HAVE_EVENT_TRACKERS"]
confidence: rage.tools exe-ghidra-medium
---
## _DOES_EVENT_TRACKERS_EXIST_FOR_PED

```c
// 0x8E6BEA54E2E4BB72
BOOL _DOES_EVENT_TRACKERS_EXIST_FOR_PED(Ped p0);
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
 "evidence": "true when any of +0xbf0/+0xbf8/+0xc00/+0xc08 of ped component 144fdf400 is set (any-index form of 2AD8); scripts then call _EVENT_FLUSH_PED_RESPONSE_EVENT_TRACKER or _EVENT_RESET_PED_RESPONSES",
 "estimate": "EVENT::_DOES_INTELLIGENCE_HAVE_EVENT_TRACKERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed) -> bool: true when any of +0xbf0/+0xbf8/+0xc00/+0xc08 of component 144fdf400 is set (the indexed form is 2AD8); gamemodes.story000; name forced by order as for 2AD8"
}
```
