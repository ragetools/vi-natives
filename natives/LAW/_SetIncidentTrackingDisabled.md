---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_INCIDENT_TRACKING_DISABLED

```c
// 0x17F3890A33BB0E1C
void _SET_INCIDENT_TRACKING_DISABLED(BOOL p0);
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
 "estimate": "LAW::_SET_INCIDENT_TRACKING_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): FUN_143e96260 sets bit 6 of global DAT_14a1e8940 (crime suppression byte; 0xD41C bit 5, 0xBD98 bit 7); mask 0x54 (bits 2,4,6) makes FUN_142f498f0 and FUN_142f48e70 skip the incident update that moves an incident's last known position +0x2b00 to its suspect ped; 82 calls with SET_PED_CONFIG_FLAG; between 0x37C6 and 0x9B10"
}
```
