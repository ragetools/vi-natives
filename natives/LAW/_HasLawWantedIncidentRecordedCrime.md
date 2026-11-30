---
ns: LAW
aliases: ["_HAS_LAW_RECORDED_CRIME_IN_INCIDENT"]
confidence: rage.tools estimate low
---
## _HAS_LAW_WANTED_INCIDENT_RECORDED_CRIME

```c
// 0xA63AF79C781BB541
BOOL _HAS_LAW_WANTED_INCIDENT_RECORDED_CRIME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E88FC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_HAS_LAW_WANTED_INCIDENT_RECORDED_CRIME",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds the wanted incident by id and scans its +0x174 entries (0x110 bytes at +0x180) for key +0x108 == hash; the caller checks IS_INCIDENT_VALID first. That the entries are crimes is a guess."
}
```
