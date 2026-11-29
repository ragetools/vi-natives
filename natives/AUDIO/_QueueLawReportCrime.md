---
ns: AUDIO
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_CRIME

```c
// 0xE97A422A2EF46064
BOOL _QUEUE_LAW_REPORT_CRIME(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF7630",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_QUEUE_LAW_REPORT_CRIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (crime hash, ped) -> bool: 145750f80 builds a crime record (type +0xc0, perpetrator ped), 145b3b830 wraps it as report type 5, 140365c60 posts it to the report queue (lock DAT_14a9fbde8, enable DAT_14a9fbdd0); scripts pass crime_theft_vehicle / crime_theft_plane / crime_robbery; the 'law report' noun is a guess (CANCEL_ALL_POLICE_REPORTS uses another system, DAT_14a9f69e0)"
}
```
