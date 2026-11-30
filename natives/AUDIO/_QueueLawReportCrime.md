---
ns: AUDIO
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_CRIME

```c
// 0xE97A422A2EF46064
BOOL _QUEUE_LAW_REPORT_CRIME(Hash p0, Ped p1);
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
 "estimate_evidence": "145750f80 builds a crime record (type, perpetrator ped), 145b3b830 wraps it as report type 5, 140365c60 posts it to the report queue (lock 14a9fbde8, as the _NOTIFY_LAW_REPORTS pair)"
}
```
