---
ns: LAW
aliases: ["_SET_INCIDENT_TRACKING_DISABLED"]
confidence: rage.tools estimate low
---
## _SET_INVESTIGATIONS_SUPPRESSED

```c
// 0x17F3890A33BB0E1C
void _SET_INVESTIGATIONS_SUPPRESSED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E90930",
 "calls": 82,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_SET_INVESTIGATIONS_SUPPRESSED",
 "estimate_confidence": "low",
 "estimate_evidence": "143e96260 sets bit 6 of global byte 0x14a1e8940 (0xD41C sets bit 5); bits 2/4/6 make the incident update functions skip; 79 calls always paired with 0xD41C during cutscenes"
}
```
