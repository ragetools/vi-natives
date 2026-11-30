---
ns: LAW
aliases: ["_HALT_INCIDENT"]
confidence: rage.tools estimate low
---
## _IMMEDIATELY_REPORT_INCIDENT

```c
// 0x075570F6E288FDC5
void _IMMEDIATELY_REPORT_INCIDENT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E825E0",
 "calls": 79,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_IMMEDIATELY_REPORT_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "finds the incident in pool 0x14a02ceb8 (0x141397390); if active sets +0xb26e bit 2, creates a law dispatch response (0x145bba060), sets +0xaca8 |= 0xf and marks law peds who can see the target; scripts call it on the wanted incident when arresting the player"
}
```
