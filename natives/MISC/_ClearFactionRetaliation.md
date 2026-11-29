---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_FACTION_RETALIATION

```c
// 0x22F9E65651D3EEE8
void _CLEAR_FACTION_RETALIATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C064D0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_FACTION_RETALIATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (faction hash: \"kingfishers\", \"san4san\") -> thunk 142afc410: record of the compound-manager faction map (142ace180, DAT_147bd1c88); if +4 != 0 zeroes +4/+8/+0xc and posts event type 1 to DAT_14ab7f658; +4 is set to -1 by 0xC3939178C5E11AA9 (SET_F..) and read by 0x9DE59DC1E06795F6 (GET_F..); callers vehiclehitsquad, drivebyplayer; RETALIATION guessed from those programs; conflicts w"
}
```
